#!/usr/bin/env bash
# Brings a repository's GitHub side in line with PLAYBOOK.md: its labels, its merge settings and
# the ruleset on its main branch, and its project board (status, views, readme, link to the
# repository). Running it again changes only what differs. The required checks of the ruleset
# are set by hand: it lists the ones there are.
#
# Usage: scripts/apply.sh [--light] <owner>/<repo> "<Project title>"
#   --light: for this repository itself, which has no app and no docs site (docs/DECISIONS.md, D4).
#            The board's readme links to the files in the repository, and code scanning is not
#            asked for.
# Needs gh (logged in with the project scope) and jq. Works for a user's projects.
set -euo pipefail

usage='usage: apply.sh [--light] <owner>/<repo> "<Project title>"'
light=false
if [[ ${1:-} == --light ]]; then
    light=true
    shift
fi
repo=${1:?$usage}
title=${2:?$usage}
owner=${repo%%/*}
here=$(cd "$(dirname "$0")/.." && pwd)

statuses=("Backlog" "Ready" "In progress" "In review" "Done")
colours=("GRAY" "BLUE" "YELLOW" "PURPLE" "GREEN")
visible=("Title" "Status" "Labels" "Milestone" "Linked pull requests")

gql() { gh api graphql "$@"; }

# --- Labels ------------------------------------------------------------------------------------
existing=$(gh label list --repo "$repo" --limit 200 --json name --jq '.[].name')
if grep -qx enhancement <<<"$existing" && ! grep -qx feature <<<"$existing"; then
    gh label edit enhancement --repo "$repo" --name feature >/dev/null
    echo "label: enhancement renamed to feature"
fi
jq -c '.[]' "$here/scripts/labels.json" | while read -r label; do
    name=$(jq -r .name <<<"$label")
    gh label create "$name" --repo "$repo" --force \
        --color "$(jq -r .color <<<"$label")" --description "$(jq -r .description <<<"$label")" >/dev/null
    echo "label: $name"
done

# --- Repository --------------------------------------------------------------------------------
gh repo edit "$repo" --enable-merge-commit --enable-squash-merge=false --enable-rebase-merge=false \
    --delete-branch-on-merge >/dev/null
echo "repository: merge commits only, branches deleted after merging"
gh api -X PUT "repos/$repo/private-vulnerability-reporting" >/dev/null
echo "repository: private vulnerability reporting on"

branch=$(gh api "repos/$repo" --jq .default_branch)
docs="https://$owner.github.io/${repo#*/}"
ruleset=$(gh api "repos/$repo/rulesets" --jq '[.[] | select(.target == "branch")][0].id // empty')
if [[ -z $ruleset ]]; then
    gh api -X POST "repos/$repo/rulesets" --input - >/dev/null <<JSON
{"name": "$branch", "target": "branch", "enforcement": "active",
 "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
 "rules": [{"type": "deletion"}, {"type": "non_fast_forward"},
           {"type": "pull_request", "parameters": {"allowed_merge_methods": ["merge"], "required_approving_review_count": 0,
            "dismiss_stale_reviews_on_push": false, "require_code_owner_review": false,
            "require_last_push_approval": false, "required_review_thread_resolution": false}}]}
JSON
    echo "ruleset: made for $branch: no deletion, no force-push, changes by pull request"
    ruleset=$(gh api "repos/$repo/rulesets" --jq '[.[] | select(.target == "branch")][0].id')
fi
rules=$(gh api "repos/$repo/rulesets/$ruleset" --jq '[.rules[].type] | join(" ")')
targets=$(gh api "repos/$repo/rulesets/$ruleset" --jq '.conditions.ref_name.include | join(" ")')
[[ " $targets " == *" ~DEFAULT_BRANCH "* || " $targets " == *" refs/heads/$branch "* ]] \
    || echo "ruleset: WARNING it applies to '${targets:-no branch}', not to $branch; set its target branch by hand"
methods=$(gh api "repos/$repo/rulesets/$ruleset" \
    --jq '[.rules[] | select(.type == "pull_request") | .parameters.allowed_merge_methods // [] | .[]] | join(" ")')
[[ -z $methods || $methods == merge ]] \
    || echo "ruleset: WARNING its pull request rule allows $methods; allow merge only"
wanted_rules=(deletion non_fast_forward pull_request required_status_checks)
$light || wanted_rules+=(code_scanning)
for rule in "${wanted_rules[@]}"; do
    [[ " $rules " == *" $rule "* ]] || echo "ruleset: WARNING it has no rule $rule; add it by hand (see PLAYBOOK.md)"
done
echo "ruleset: required checks: $(gh api "repos/$repo/rulesets/$ruleset" \
    --jq '[.rules[] | select(.type == "required_status_checks") | .parameters.required_status_checks[].context] | join(", ")')"

# --- Project -----------------------------------------------------------------------------------
number=$(gh project list --owner "$owner" --limit 100 --format json \
    --jq ".projects[] | select(.title == \"$title\") | .number" | head -1)
if [[ -z $number ]]; then
    number=$(gh project create --owner "$owner" --title "$title" --format json --jq .number)
    echo "project: made $title (#$number)"
fi
gh project edit "$number" --owner "$owner" --visibility PUBLIC \
    --description "Roadmap: features, known issues and releases" >/dev/null
gh project link "$number" --owner "$owner" --repo "$repo" >/dev/null 2>&1 || true
echo "project: $title is https://github.com/users/$owner/projects/$number, public, linked to $repo"

project=$(gql -f query="{user(login:\"$owner\"){projectV2(number:$number){id
    items(first:1){totalCount}
    fields(first:50){nodes{... on ProjectV2FieldCommon{id name} ... on ProjectV2SingleSelectField{options{id name color description}}}}
    views(first:50){nodes{id name}}}}}" --jq .data.user.projectV2)
project_id=$(jq -r .id <<<"$project")
field() { jq -r --arg n "$1" '.fields.nodes[] | select(.name == $n) | .id' <<<"$project"; }

# Status: other statuses are only replaced on an empty board, as that clears every item's status. A
# colour can change at any time: the ids go along, so every item keeps its status
want=$(jq -nc '[$ARGS.positional | .[:length/2] as $names | .[length/2:] as $colours
    | range($names | length) | {name: $names[.], color: $colours[.], description: ""}]' \
    --args "${statuses[@]}" "${colours[@]}")
have=$(jq -c '[.fields.nodes[] | select(.name == "Status") | .options[]]' <<<"$project")
names() { jq -c 'map(.name)' <<<"$1"; }
set_statuses() {  # options
    jq -n --arg field "$(field Status)" --argjson options "$1" '{
        query: "mutation($field:ID!,$options:[ProjectV2SingleSelectFieldOptionInput!]){updateProjectV2Field(input:{fieldId:$field,singleSelectOptions:$options}){projectV2Field{... on ProjectV2FieldCommon{name}}}}",
        variables: {field: $field, options: $options}}' | gql --input - >/dev/null
}
if [[ $(names "$want") == "$(names "$have")" ]]; then
    if [[ $(jq -c 'map(.color)' <<<"$want") == "$(jq -c 'map(.color)' <<<"$have")" ]]; then
        echo "status: as in the playbook"
    else
        set_statuses "$(jq -nc --argjson want "$want" --argjson have "$have" \
            '[$have, $want] | transpose | map(.[0] + {color: .[1].color})')"
        echo "status: gave them the colours of the playbook"
    fi
elif [[ $(jq .items.totalCount <<<"$project") == 0 ]]; then
    set_statuses "$want"
    echo "status: set to ${statuses[*]}"
else
    echo "status: WARNING the board has items and its statuses are $(names "$have"); change them by hand to $(names "$want")"
fi

# Views
ids=""
for name in "${visible[@]}"; do ids+="\"$(field "$name")\","; done
view_id() { jq -r --arg n "$1" '.views.nodes[] | select(.name == $n) | .id' <<<"$project" | head -1; }
set_view() {  # name layout filter
    local id
    id=$(view_id "$1")
    if [[ -z $id && $1 == Everything ]]; then id=$(view_id "View 1"); fi
    if [[ -z $id ]]; then
        id=$(gql -f query="mutation{createProjectV2View(input:{projectId:\"$project_id\",name:\"$1\",layout:$2}){projectV2View{id}}}" \
            --jq .data.createProjectV2View.projectV2View.id)
    fi
    gql -f query="mutation{updateProjectV2View(input:{viewId:\"$id\",name:\"$1\",layout:$2,filter:\"$3\",configuration:{visibleFieldIds:[${ids%,}]}}){projectV2View{name}}}" >/dev/null
    echo "view: $1"
}
set_view "Everything" TABLE_LAYOUT ""
set_view "Features" BOARD_LAYOUT "label:feature"
set_view "Known issues" TABLE_LAYOUT "label:bug"

# Readme
if $light; then
    files="https://github.com/$repo/blob/$branch"
    pages=("$files/docs/ROADMAP.md" "$files/docs/DECISIONS.md")
    readme="The roadmap of $title: what comes next, and the problems found.

- [Roadmap](${pages[0]})
- [Decisions](${pages[1]})"
else
    pages=("$docs/project/roadmap" "$docs/project/known-issues" "$docs/project/changelog")
    readme="The roadmap of $title: features, known issues and releases. Each release is a milestone.

- [Roadmap](${pages[0]}/)
- [Known issues](${pages[1]}/)
- [Changelog](${pages[2]}/)"
fi
# Only an empty readme is set: one the board has may say more, and is the owner's.
have_readme=$(gql -f query="{user(login:\"$owner\"){projectV2(number:$number){readme}}}" --jq '.data.user.projectV2.readme // ""')
if [[ -z $have_readme ]]; then
    gh project edit "$number" --owner "$owner" --readme "$readme" >/dev/null
    echo "readme: set, with links to ${pages[*]##*/}"
else
    for page in "${pages[@]}"; do
        # The part after the address, as an older readme may write the address differently
        [[ $have_readme == *"/${page##*/}"* ]] \
            || echo "readme: WARNING the board's readme does not link to $page; add it by hand"
    done
    echo "readme: kept the board's own"
fi

# Fields and views the playbook does not have are listed, not removed: they may hold data
builtin='^(Title|Assignees|Status|Labels|Linked pull requests|Milestone|Repository|Reviewers|Parent issue|Sub-issues progress|Created|Updated|Closed|Issue type)$'
extra_fields=$(jq -r '.fields.nodes[].name' <<<"$project" | grep -Ev "$builtin" || true)
extra_views=$(jq -r '.views.nodes[].name' <<<"$project" | grep -Ev '^(Everything|Features|Known issues|View 1)$' || true)
[[ -n $extra_fields ]] && echo "fields: WARNING not in the playbook, remove by hand: $(tr '\n' ',' <<<"$extra_fields" | sed 's/,$//; s/,/, /g')"
[[ -n $extra_views ]] && echo "views: WARNING not in the playbook, remove by hand: $(tr '\n' ',' <<<"$extra_views" | sed 's/,$//; s/,/, /g')"

# Workflows can't be switched on through the API. Read here, not with the rest of the project:
# replacing the statuses of a new board switches off the workflows that set one.
workflows=$(gql -f query="{user(login:\"$owner\"){projectV2(number:$number){workflows(first:20){nodes{name enabled}}}}}" \
    --jq .data.user.projectV2.workflows.nodes)
wanted_workflows=("Item added to project" "Pull request linked to issue" "Item closed" "Pull request merged" "Auto-add to project")
off=()
for w in "${wanted_workflows[@]}"; do
    [[ $(jq -r --arg n "$w" '.[] | select(.name == $n) | .enabled' <<<"$workflows") == true ]] || off+=("$w")
done
if ((${#off[@]})); then
    echo "workflows: switch these on by hand in the board's ⋯ → Workflows (see PLAYBOOK.md):"
    printf '  - %s\n' "${off[@]}"
else
    echo "workflows: all on"
fi

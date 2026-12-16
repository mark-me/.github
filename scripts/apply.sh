#!/usr/bin/env bash
# Brings a repository's GitHub side in line with PLAYBOOK.md: its labels, and its project board
# (status, views, link to the repository). Running it again changes only what differs.
#
# Usage: scripts/apply.sh <owner>/<repo> "<Project title>"
# Needs gh (logged in with the project scope) and jq. Works for a user's projects.
set -euo pipefail

repo=${1:?usage: apply.sh <owner>/<repo> "<Project title>"}
title=${2:?usage: apply.sh <owner>/<repo> "<Project title>"}
owner=${repo%%/*}
here=$(cd "$(dirname "$0")/.." && pwd)

statuses=("Backlog" "Ready" "In progress" "In review" "Done")
visible=("Title" "Status" "Labels" "Milestone" "Linked pull requests")

gql() { gh api graphql "$@"; }

# --- Labels ------------------------------------------------------------------------------------
existing=$(gh label list --repo "$repo" --limit 200 --json name --jq '.[].name')
if grep -qx enhancement <<<"$existing" && ! grep -qx feature <<<"$existing"; then
    gh label edit enhancement --repo "$repo" --name feature >/dev/null
    echo "label: enhancement renamed to feature"
fi
jq -c '.[]' "$here/labels.json" | while read -r label; do
    name=$(jq -r .name <<<"$label")
    gh label create "$name" --repo "$repo" --force \
        --color "$(jq -r .color <<<"$label")" --description "$(jq -r .description <<<"$label")" >/dev/null
    echo "label: $name"
done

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
    fields(first:50){nodes{... on ProjectV2FieldCommon{id name} ... on ProjectV2SingleSelectField{options{name}}}}
    views(first:50){nodes{id name}}
    workflows(first:20){nodes{name enabled}}}}}" --jq .data.user.projectV2)
project_id=$(jq -r .id <<<"$project")
field() { jq -r --arg n "$1" '.fields.nodes[] | select(.name == $n) | .id' <<<"$project"; }

# Status: the options are only replaced on an empty board, as replacing them clears every item's status
want=$(printf '%s\n' "${statuses[@]}" | jq -R . | jq -sc .)
have=$(jq -c '[.fields.nodes[] | select(.name == "Status") | .options[].name]' <<<"$project")
if [[ $want == "$have" ]]; then
    echo "status: as in the playbook"
elif [[ $(jq .items.totalCount <<<"$project") == 0 ]]; then
    options=$(printf '{name:"%s",color:GRAY,description:""},' "${statuses[@]}")
    gql -f query="mutation{updateProjectV2Field(input:{fieldId:\"$(field Status)\",singleSelectOptions:[${options%,}]}){projectV2Field{... on ProjectV2FieldCommon{name}}}}" >/dev/null
    echo "status: set to ${statuses[*]}"
else
    echo "status: WARNING the board has items and its statuses are $have; change them by hand to $want"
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

# Workflows can't be switched on through the API
wanted_workflows=("Item added to project" "Pull request linked to issue" "Item closed" "Pull request merged" "Auto-add to project")
off=()
for w in "${wanted_workflows[@]}"; do
    [[ $(jq -r --arg n "$w" '.workflows.nodes[] | select(.name == $n) | .enabled' <<<"$project") == true ]] || off+=("$w")
done
if ((${#off[@]})); then
    echo "workflows: switch these on by hand in the board's ⋯ → Workflows (see PLAYBOOK.md):"
    printf '  - %s\n' "${off[@]}"
else
    echo "workflows: all on"
fi

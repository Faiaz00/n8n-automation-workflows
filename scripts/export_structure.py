"""Reduce an n8n workflow export to its structure only.

Keeps each node's name, type, version and canvas position plus the
connections between nodes. All parameters, code, prompts, credentials,
webhook IDs, settings and sticky notes are dropped.

Usage: python3 export_structure.py INPUT.json OUTPUT.json
"""
import json
import sys

STICKY = "n8n-nodes-base.stickyNote"


def structure(workflow):
    nodes = [
        {
            "name": node["name"],
            "type": node["type"],
            "typeVersion": node["typeVersion"],
            "position": node["position"],
            "parameters": {},
        }
        for node in workflow["nodes"]
        if node["type"] != STICKY
    ]
    names = {n["name"] for n in nodes}
    connections = {
        src: {
            kind: [[{"node": c["node"], "type": c["type"], "index": c["index"]}
                    for c in (branch or []) if c["node"] in names]
                   for branch in (branches or [])]
            for kind, branches in outputs.items()
        }
        for src, outputs in workflow["connections"].items()
        if src in names
    }
    return {"name": workflow["name"], "nodes": nodes, "connections": connections}


if __name__ == "__main__":
    src, dest = sys.argv[1], sys.argv[2]
    with open(src) as f:
        data = json.load(f)
    with open(dest, "w") as f:
        json.dump(structure(data.get("workflow", data)), f, indent=2, ensure_ascii=False)
        f.write("\n")

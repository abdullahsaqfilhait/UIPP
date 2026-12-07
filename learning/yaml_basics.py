import yaml

with open("learning/example.yaml") as f:
    config = yaml.safe_load(f)

print(config)
print("Name:", config["name"])
print("Source:", config["source"], "->", type(config["source"]))
print("Loop:", config["loop"], "->", type(config["loop"]))
print("Tags:", config["tags"])
print("FPS (missing, default used):", config.get("fps", 30))

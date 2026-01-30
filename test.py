from pdb_io import read_model  
#model = read_model("6B1E.pdb")
#print(model)
#print("Model has", model.num_chains(), "chains")
model = read_model("6B1E.pdb")
print(f"Model has {model.num_chains()} chains")
for c in model.chains:
    print(c)
    for r in c.residues:
        print(r)
        for a in r.atoms:
            print(a)

from atom import Atom
from residue import Residue, create_res_id
from Chain import Chain
from model import Model


def read_model(filename):
    chains = []
    curr_chain = None
    curr_residue = None

    with open(filename) as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.startswith(("ATOM", "HETATM")):
                continue

            atom = Atom()
            atom.set_data(line)

            if curr_chain is None or curr_chain.id != atom.chain:
                curr_chain = Chain(atom.chain)
                chains.append(curr_chain)
                curr_residue = None

            res_id = create_res_id(atom.resname, atom.resnum, atom.chain)

            if curr_residue is None or curr_residue.id != res_id:
                curr_residue = Residue(atom.resname, atom.resnum, atom.chain)
                curr_chain.add_residue(curr_residue)

            curr_residue.add_atom(atom)

    return Model(chains)

 
   

              
                

    
def create_res_id(resname, resnum, chain):
    return f"{resname}.{resnum}.{chain}"


class Residue:
    def __init__(self, resname=None, resnum=None, chain=None):
        self.resname = resname
        self.resnum = resnum
        self.chain = chain
        self.id = create_res_id(resname, resnum, chain)
        self.atoms = []

    def add_atom(self, atom):
        self.atoms.append(atom)

    def minimum_distance(self, other):
        min_dist = float("inf")
        for a1 in self.atoms:
            for a2 in other.atoms:
                d = a1.distance(a2)
                if d < min_dist:
                    min_dist = d
        return min_dist

    def __repr__(self):
        return f"<Residue {self.resname}{self.resnum} Chain={self.chain} Atoms={len(self.atoms)}>"

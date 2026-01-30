class Chain:
    def __init__(self, chain_id=None):
        self.id = chain_id
        self.residues = []

    def add_residue(self, residue):
        self.residues.append(residue)

    def __repr__(self):
        return f"<Chain {self.id} Residues={len(self.residues)}>"

class Model:
    def __init__(self, chains):
        self.chains = chains
        self.residues = []
        self.atoms = []
        self._index()

    def _index(self):
        for chain in self.chains:
            for res in chain.residues:
                self.residues.append(res)
                self.atoms.extend(res.atoms)

    def num_chains(self):
        return len(self.chains)

    def num_residues(self):
        return len(self.residues)

    def num_atoms(self):
        return len(self.atoms)

    def get_chain(self, chain_id):
        for c in self.chains:
            if c.id == chain_id:
                return c
        return None

    def select_atoms(self, name=None, chain=None):
        return [
            a for a in self.atoms
            if (name is None or a.name == name)
            and (chain is None or a.chain == chain)
        ]

    def __repr__(self):
        return f"<Model chains={self.num_chains()} residues={self.num_residues()} atoms={self.num_atoms()}>"

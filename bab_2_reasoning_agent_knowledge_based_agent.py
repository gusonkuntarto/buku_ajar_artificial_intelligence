import os
import pandas as pd


class KnowledgeBasedAgent:
    """Agen Penalaran Berbasis Pengetahuan (KBA) dengan mesin inferensi deduktif."""

    def __init__(self):
        # Basis Pengetahuan (KB) menyimpan fakta berupa tuple (predikat, subjek, objek)
        self.facts = set()
        self.rules = []

    def tell_fact(self, predicate, subject, object_val=None):
        """Menambahkan fakta awal ke dalam Basis Pengetahuan."""
        self.facts.add((predicate, subject, object_val))

    def add_rule(self, rule_func):
        """Menambahkan aturan inferensi logika."""
        self.rules.append(rule_func)

    def infer(self):
        """Menjalankan mesin inferensi deduktif (Modus Ponens) hingga konvergen."""
        new_inferences = True
        while new_inferences:
            new_inferences = False
            for rule in self.rules:
                inferred = rule(self.facts)
                for item in inferred:
                    if item not in self.facts:
                        self.facts.add(item)
                        new_inferences = True

    def ask(self, predicate, subject):
        """Mengajukan kueri logika ke Basis Pengetahuan."""
        return any(f[0] == predicate and f[1] == subject for f in self.facts)


def run_reasoning_agent_demo(csv_path='wisata_nusantara.csv'):
    print("=== DEMO REASONING AGENT (FOL & KBA) ===")
    if not os.path.exists(csv_path):
        print(f"Error: File '{csv_path}' tidak ditemukan. Silakan unduh dataset terlebih dahulu.")
        return

    df = pd.read_csv(csv_path)
    kba = KnowledgeBasedAgent()

    # Ekstraksi fakta dasar dari dataset
    for _, row in df.head(20).iterrows():
        name = str(row['nama_wisata'])
        prov = str(row['provinsi'])

        if any(kw in name for kw in ['Air Terjun', 'Pantai', 'Danau', 'Gunung']):
            kba.tell_fact('IsWisataAlamCandidate', name)
        if any(kw in name for kw in ['Museum', 'Candi', 'Pura']):
            kba.tell_fact('IsWisataBudayaCandidate', name)
        kba.tell_fact('InProvinsi', name, prov)

    # Definisi Aturan Inferensi Logika (FOL)
    def rule_wisata_alam(facts):
        return [('IsWisataAlam', f[1], None) for f in facts if f[0] == 'IsWisataAlamCandidate']

    def rule_wisata_budaya(facts):
        return [('IsWisataBudaya', f[1], None) for f in facts if f[0] == 'IsWisataBudayaCandidate']

    def rule_rekomendasi_bali(facts):
        wisata_alam = {f[1] for f in facts if f[0] == 'IsWisataAlam'}
        in_bali = {f[1] for f in facts if f[0] == 'InProvinsi' and f[2] == 'Bali'}
        return [('IsRekomendasiBali', d, None) for d in wisata_alam.intersection(in_bali)]

    kba.add_rule(rule_wisata_alam)
    kba.add_rule(rule_wisata_budaya)
    kba.add_rule(rule_rekomendasi_bali)

    # Jalankan proses penalaran
    kba.infer()

    # Evaluasi fakta terinferensi
    for sample in df['nama_wisata'].head(10):
        print(f"Destinasi: {sample}")
        print(f"  - Wisata Alam?      : {kba.ask('IsWisataAlam', sample)}")
        print(f"  - Wisata Budaya?    : {kba.ask('IsWisataBudaya', sample)}")
        print(f"  - Rekomendasi Bali? : {kba.ask('IsRekomendasiBali', sample)}")


if __name__ == '__main__':
    run_reasoning_agent_demo()
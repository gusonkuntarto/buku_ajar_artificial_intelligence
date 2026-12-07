import os
import pandas as pd


def solve_itinerary_csp(destinations, slots=3):
    """
    Agen perencana jadwal wisata berbasis Constraint Satisfaction Problem (CSP).
    Kendala:
    1. All-Different: Tidak boleh ada tempat wisata ganda.
    2. Konsistensi Provinsi: Destinasi berurutan harus berada di provinsi yang sama.
    """
    solutions = []

    def backtrack(assignment):
        if len(assignment) == slots:
            solutions.append(dict(assignment))
            return

        slot_idx = len(assignment)
        var_name = f"Slot_{slot_idx}"

        for d in destinations:
            name = d['nama_wisata']
            prov = d['provinsi']

            # Kendala 1: All Different
            if name in assignment.values():
                continue

            # Kendala 2: Konsistensi Provinsi
            if slot_idx > 0:
                prev_dest_name = assignment[f"Slot_{slot_idx - 1}"]
                prev_prov = [
                    x['provinsi'] for x in destinations if x['nama_wisata'] == prev_dest_name
                ][0]
                if prov != prev_prov:
                    continue

            assignment[var_name] = name
            backtrack(assignment)
            del assignment[var_name]

    backtrack({})
    return solutions


class PartialOrderPlanner:
    """Representasi struktur dasar Partial Order Planning (POP)."""

    def __init__(self):
        self.actions = ['Start', 'Finish']
        self.orderings = [('Start', 'Finish')]
        self.causal_links = []  # Format: (Aksi_Awal, Kondisi, Aksi_Tujuan)

    def add_action(self, action_name, preconds, effects):
        self.actions.append(action_name)
        self.orderings.append(('Start', action_name))
        self.orderings.append((action_name, 'Finish'))
        for p in preconds:
            self.causal_links.append(('Start', p, action_name))


def run_planning_agent_demo(csv_path='wisata_nusantara.csv'):
    print("=== DEMO PLANNING AGENT (CSP & POP) ===")
    if not os.path.exists(csv_path):
        print(f"Error: File '{csv_path}' tidak ditemukan. Silakan unduh dataset terlebih dahulu.")
        return

    df = pd.read_csv(csv_path)
    sample_dests = df.dropna(subset=['provinsi', 'kota_kabupaten']).head(25).to_dict('records')

    # Eksekusi CSP Planner
    plans = solve_itinerary_csp(sample_dests, slots=3)
    print(f"Jumlah Rencana Perjalanan Valid Terbentuk (CSP): {len(plans)}")
    if plans:
        print("Sampel Rencana Perjalanan 1:", plans[0])

    # Eksekusi POP Agent
    pop = PartialOrderPlanner()
    pop.add_action('SewaMobil', ['UangCukup'], ['AdaMobil'])
    pop.add_action('KunjungiDestinasi', ['AdaMobil'], ['DestinasiDikunjungi'])
    print("Daftar Aksi POP:", pop.actions)
    print("Daftar Causal Links POP:", pop.causal_links)


if __name__ == '__main__':
    run_planning_agent_demo()
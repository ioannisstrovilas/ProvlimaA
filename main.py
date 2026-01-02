import sys

STOP_CODONS = {"TAA", "TAG", "TGA"}
START_CODON = "ATG"

def is_simple_protein_coding(seq):
    # simple protein coding = μηκος πολλαπλασιο του 3, ξεκιναει με κωδικονιο εναρξης, καταληγει σε κωδικονιο ληξης,
    # χωρις αλλα κωδικονια ληξης ενδιαμεσα

    #μηκος πολλαπλασιο του 3:
    if len(seq) % 3 != 0:
        return False

     # start codon
    if not seq.startswith(START_CODON):
        return False

    # stop codon στο τέλος
    last_codon = seq[-3:]
    if last_codon not in STOP_CODONS:
        return False

    # ελεγχος για stop codon στο ενδιαμεσο
    for i in range(3, len(seq) - 3, 3):
        if seq[i:i+3] in STOP_CODONS:
            return False

    return True

for line in sys.stdin:
    seq = line.strip().upper()
    # αφαιρει κενα και τα μετατρεπει σε κεφαλαια
    if not seq:
        continue

    if is_simple_protein_coding(seq):
        print("YES")
    else:
        print("NO")
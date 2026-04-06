from flask import Blueprint, request, jsonify, render_template
from app import db
from models import Electeur, Candidat, Vote, Election

main = Blueprint('main', __name__)

# ─── PAGE D'ACCUEIL ───────────────────────────────────────────────
@main.route('/')
def index():
    elections = Election.query.filter_by(active=True).all()
    return render_template('index.html', elections=elections)

# ─── ÉLECTEURS ────────────────────────────────────────────────────
@main.route('/electeurs', methods=['POST'])
def create_electeur():
    data = request.json

    if Electeur.query.filter_by(email=data['email']).first():
        return jsonify({"error": "Email déjà enregistré"}), 409

    electeur = Electeur(nom=data['nom'], email=data['email'])
    electeur.set_password(data['mot_de_passe'])

    db.session.add(electeur)
    db.session.commit()
    return jsonify({"id": electeur.id, "message": "Électeur créé avec succès"}), 201


@main.route('/electeurs', methods=['GET'])
def list_electeurs():
    electeurs = Electeur.query.all()
    return jsonify([
        {"id": e.id, "nom": e.nom, "email": e.email, "has_voted": e.has_voted}
        for e in electeurs
    ])

# ─── ÉLECTIONS ────────────────────────────────────────────────────
@main.route('/elections', methods=['POST'])
def create_election():
    data = request.json
    election = Election(titre=data['titre'], description=data.get('description', ''))
    db.session.add(election)
    db.session.commit()
    return jsonify({"id": election.id, "message": "Élection créée"}), 201


@main.route('/elections', methods=['GET'])
def list_elections():
    elections = Election.query.all()
    return jsonify([
        {"id": el.id, "titre": el.titre, "active": el.active}
        for el in elections
    ])

# ─── CANDIDATS ────────────────────────────────────────────────────
@main.route('/candidats', methods=['POST'])
def create_candidat():
    data = request.json
    candidat = Candidat(nom=data['nom'], election_id=data['election_id'])
    db.session.add(candidat)
    db.session.commit()
    return jsonify({"id": candidat.id, "message": "Candidat ajouté"}), 201


@main.route('/elections/<int:election_id>/candidats', methods=['GET'])
def list_candidats(election_id):
    candidats = Candidat.query.filter_by(election_id=election_id).all()
    return jsonify([
        {"id": c.id, "nom": c.nom, "nb_votes": c.nb_votes()}
        for c in candidats
    ])

# ─── VOTE ─────────────────────────────────────────────────────────
@main.route('/vote', methods=['POST'])
def voter():
    data = request.json
    electeur_id = data['electeur_id']
    candidat_id = data['candidat_id']
    election_id = data['election_id']

    electeur = Electeur.query.get(electeur_id)
    if not electeur:
        return jsonify({"error": "Électeur introuvable"}), 404

    # Anti double vote
    vote_existant = Vote.query.filter_by(
        electeur_id=electeur_id, election_id=election_id
    ).first()
    if vote_existant:
        return jsonify({"error": "Cet électeur a déjà voté pour cette élection"}), 403

    vote = Vote(electeur_id=electeur_id, candidat_id=candidat_id, election_id=election_id)
    electeur.has_voted = True

    db.session.add(vote)
    db.session.commit()
    return jsonify({"message": "Vote enregistré avec succès"}), 201


# ─── RÉSULTATS ────────────────────────────────────────────────────
@main.route('/elections/<int:election_id>/resultats', methods=['GET'])
def resultats(election_id):
    candidats = Candidat.query.filter_by(election_id=election_id).all()
    resultats = [
        {"candidat": c.nom, "votes": c.nb_votes()}
        for c in candidats
    ]
    resultats.sort(key=lambda x: x['votes'], reverse=True)
    return jsonify(resultats)

from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class Electeur(db.Model):
    __tablename__ = 'electeur'

    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    mot_de_passe = db.Column(db.String(200), nullable=False)
    has_voted = db.Column(db.Boolean, default=False)

    votes = db.relationship('Vote', backref='electeur', lazy=True)

    def set_password(self, password):
        self.mot_de_passe = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.mot_de_passe, password)

    def __repr__(self):
        return f"<Electeur {self.nom} | voted={self.has_voted}>"


class Election(db.Model):
    __tablename__ = 'election'

    id = db.Column(db.Integer, primary_key=True)
    titre = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    active = db.Column(db.Boolean, default=True)

    candidats = db.relationship('Candidat', backref='election', lazy=True)

    def __repr__(self):
        return f"<Election {self.titre}>"


class Candidat(db.Model):
    __tablename__ = 'candidat'

    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False)
    election_id = db.Column(db.Integer, db.ForeignKey('election.id'), nullable=False)

    votes = db.relationship('Vote', backref='candidat', lazy=True)

    def nb_votes(self):
        return len(self.votes)

    def __repr__(self):
        return f"<Candidat {self.nom}>"


class Vote(db.Model):
    __tablename__ = 'vote'

    id = db.Column(db.Integer, primary_key=True)
    electeur_id = db.Column(db.Integer, db.ForeignKey('electeur.id'), nullable=False)
    candidat_id = db.Column(db.Integer, db.ForeignKey('candidat.id'), nullable=False)
    election_id = db.Column(db.Integer, db.ForeignKey('election.id'), nullable=False)

    __table_args__ = (
        db.UniqueConstraint('electeur_id', 'election_id', name='unique_vote_par_electeur'),
    )

    def __repr__(self):
        return f"<Vote electeur={self.electeur_id} candidat={self.candidat_id}>"

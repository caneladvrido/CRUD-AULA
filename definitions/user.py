from flask import Blueprint, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, PasswordField
from wtforms.validators import DataRequired, Length, Email, Regexp
from connection import db

auth_routes = Blueprint('auth', __name__)

class Registerform(FlaskForm):
    name = StringField('Nome', validators = [
        DataRequired(message="Nome é obrigatório"),
        Length(min=3, max=50, message="O nome precisa ter entre 3 e 50 carateres")
    ])
    email = EmailField('E-mail', validators =[
        DataRequired(message="Email é obrigatório"),
        Email(message="Email inválido")
    ])
    password = PasswordField('Senha', validators=[
        DataRequired(message="Senha é obrigatória"),
      
    ])

class User (db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    password = db.Column(db.String(100), nullable=False)
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, Email, EqualTo, Regexp


class RegisterForm(FlaskForm):
    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=32),
            Regexp(r"^[A-Za-z0-9_]+$", message="Only letters, digits and underscore are allowed"),
        ],
    )
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=10)])
    confirm = PasswordField(
        "Confirm password", validators=[DataRequired(), EqualTo("password")]
    )
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


class BioForm(FlaskForm):
    bio = TextAreaField("About me", validators=[Length(max=500)])
    submit = SubmitField("Save")


class OrderForm(FlaskForm):
    quantity = StringField("Quantity", validators=[DataRequired()])
    shipping_address = StringField("Shipping address", validators=[DataRequired(), Length(max=255)])
    submit = SubmitField("Place order")

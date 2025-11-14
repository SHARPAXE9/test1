from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    required_quantity = db.Column(db.Integer, nullable=False)
    stock_quantity = db.Column(db.Integer, nullable=False)
    date_added = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Product {self.name}>'

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        required_quantity = int(request.form['required_quantity'])
        stock_quantity = int(request.form['stock_quantity'])
        
        if not name or required_quantity < 0 or stock_quantity < 0:
            flash('올바른 값을 입력해주세요.', 'error')
            return redirect(url_for('index'))
            
        new_product = Product(
            name=name,
            required_quantity=required_quantity,
            stock_quantity=stock_quantity
        )
        
        db.session.add(new_product)
        db.session.commit()
        flash('제품이 성공적으로 저장되었습니다!', 'success')
        return redirect(url_for('index'))
    
    return render_template('index.html')

@app.route('/check_inventory')
def check_inventory():
    products = Product.query.all()
    low_stock_items = [
        {
            'name': p.name,
            'required_quantity': p.required_quantity,
            'stock_quantity': p.stock_quantity,
            'deficit': p.required_quantity - p.stock_quantity
        }
        for p in products if p.required_quantity > p.stock_quantity
    ]
    return render_template('results.html', low_stock_items=low_stock_items)

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, jsonify, request
from flask_cors import CORS
from database import init_db, get_db
from error_codes import get_error_by_code, get_all_errors
from solutions import get_solutions_for_error, add_solution
from datetime import datetime
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///errors.db'
app.config['JSON_AS_ASCII'] = False

CORS(app)

# Veritabanını başlat
init_db(app)

# ============= ERROR ENDPOINTS =============

@app.route('/api/errors', methods=['GET'])
def list_errors():
    """Tüm hata kodlarını listele"""
    try:
        errors = get_all_errors()
        return jsonify({
            'success': True,
            'count': len(errors),
            'data': errors
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/errors/<code>', methods=['GET'])
def get_error(code):
    """Belirli bir hata kodu hakkında bilgi al"""
    try:
        error = get_error_by_code(code.upper())
        if not error:
            return jsonify({
                'success': False,
                'error': f'Hata kodu {code} bulunamadı'
            }), 404
        
        return jsonify({
            'success': True,
            'data': error
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/errors/log', methods=['POST'])
def log_error():
    """Yeni bir hata olayını kaydını tut"""
    try:
        data = request.get_json()
        
        # Gerekli alanları kontrol et
        required_fields = ['code', 'vehicle_id']
        if not all(field in data for field in required_fields):
            return jsonify({
                'success': False,
                'error': f'Gerekli alanlar: {required_fields}'
            }), 400
        
        # Hata kodunun var olup olmadığını kontrol et
        error = get_error_by_code(data['code'].upper())
        if not error:
            return jsonify({
                'success': False,
                'error': f"Hata kodu '{data['code']}' bilinmiyor"
            }), 400
        
        db = get_db()
        cursor = db.cursor()
        
        timestamp = data.get('timestamp', datetime.now().isoformat())
        description = data.get('description', '')
        
        cursor.execute(
            '''INSERT INTO error_logs (code, vehicle_id, description, timestamp, status)
               VALUES (?, ?, ?, ?, ?)''',
            (data['code'].upper(), data['vehicle_id'], description, timestamp, 'ACTIVE')
        )
        db.commit()
        
        return jsonify({
            'success': True,
            'message': 'Hata başarıyla kaydedildi',
            'error_code': data['code'].upper(),
            'timestamp': timestamp
        }), 201
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/errors/<code>/solutions', methods=['GET'])
def get_error_solutions(code):
    """Hata kodu için çözüm önerileri al"""
    try:
        error = get_error_by_code(code.upper())
        if not error:
            return jsonify({
                'success': False,
                'error': f'Hata kodu {code} bulunamadı'
            }), 404
        
        solutions = get_solutions_for_error(code.upper())
        
        return jsonify({
            'success': True,
            'error_code': code.upper(),
            'error_description': error.get('description'),
            'solutions_count': len(solutions),
            'solutions': solutions
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ============= MAINTENANCE ENDPOINTS =============

@app.route('/api/maintenance', methods=['GET'])
def get_maintenance_records():
    """Tüm bakım kayıtlarını al"""
    try:
        vehicle_id = request.args.get('vehicle_id')
        
        db = get_db()
        cursor = db.cursor()
        
        if vehicle_id:
            cursor.execute(
                'SELECT * FROM maintenance_logs WHERE vehicle_id = ? ORDER BY date DESC',
                (vehicle_id,)
            )
        else:
            cursor.execute('SELECT * FROM maintenance_logs ORDER BY date DESC')
        
        records = []
        for row in cursor.fetchall():
            records.append({
                'id': row[0],
                'vehicle_id': row[1],
                'service_type': row[2],
                'description': row[3],
                'date': row[4],
                'cost': row[5]
            })
        
        return jsonify({
            'success': True,
            'count': len(records),
            'data': records
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/maintenance', methods=['POST'])
def add_maintenance_record():
    """Yeni bir bakım kaydı ekle"""
    try:
        data = request.get_json()
        
        required_fields = ['vehicle_id', 'service_type', 'date']
        if not all(field in data for field in required_fields):
            return jsonify({
                'success': False,
                'error': f'Gerekli alanlar: {required_fields}'
            }), 400
        
        db = get_db()
        cursor = db.cursor()
        
        cursor.execute(
            '''INSERT INTO maintenance_logs (vehicle_id, service_type, description, date, cost)
               VALUES (?, ?, ?, ?, ?)''',
            (
                data['vehicle_id'],
                data['service_type'],
                data.get('description', ''),
                data['date'],
                data.get('cost', 0)
            )
        )
        db.commit()
        
        return jsonify({
            'success': True,
            'message': 'Bakım kaydı başarıyla eklendi'
        }), 201
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ============= HEALTH CHECK =============

@app.route('/api/health', methods=['GET'])
def health_check():
    """Sistemin sağlığını kontrol et"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    }), 200


# ============= ERROR HANDLERS =============

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint bulunamadı'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'İç sunucu hatası'
    }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

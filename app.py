from flask import Flask, request, jsonify
import matplotlib
matplotlib.use('Agg')  # Necesario en entornos sin GUI
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

@app.route('/plot', methods=['POST'])
def generate_plot():
    try:
        data = request.json.get('data', [])
        
        # Crear gráfico
        plt.figure()
        plt.plot(data)
        plt.title('Gráfico generado desde n8n')
        
        # Guardar en buffer
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        
        # Convertir a base64
        img_base64 = base64.b64encode(buf.read()).decode('utf-8')
        plt.close()  # Liberar memoria
        
        return jsonify({
            'success': True,
            'image': img_base64
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)

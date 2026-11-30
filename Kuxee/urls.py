"""
URL configuration for Kuxee project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponseNotFound

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('usuarios.urls')),
]

# Permite cargar imágenes y archivos multimedia en modo desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


HTML_404 = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Página no encontrada (404) - Kuxee</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #f8fafc 0%, #eff6ff 100%);
            color: #0f172a;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }
        .navbar-404 {
            background: #ffffff;
            border-bottom: 1px solid #e2e8f0;
            padding: 16px 30px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
        }
        .brand-404 {
            font-size: 1.6rem;
            font-weight: 900;
            color: #2563eb;
            text-decoration: none;
            display: flex;
            align-items: center;
            gap: 8px;
            letter-spacing: -0.5px;
        }
        .main-404 {
            flex: 1;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 30px 20px;
        }
        .card-404 {
            background: #ffffff;
            max-width: 520px;
            width: 100%;
            border-radius: 20px;
            padding: 48px 36px;
            text-align: center;
            border: 1px solid #e2e8f0;
            box-shadow: 0 18px 40px rgba(15, 23, 42, 0.07);
            animation: aparecer 0.35s ease-out;
        }
        @keyframes aparecer {
            from { opacity: 0; transform: translateY(12px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .icon-circle {
            width: 88px;
            height: 88px;
            margin: 0 auto 22px auto;
            border-radius: 50%;
            background: linear-gradient(135deg, #dbeafe, #eff6ff);
            color: #2563eb;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2.4rem;
            box-shadow: 0 8px 20px rgba(37, 99, 235, 0.14);
        }
        .code-404 {
            font-size: 4.5rem;
            font-weight: 900;
            line-height: 1;
            margin-bottom: 12px;
            background: linear-gradient(135deg, #2563eb, #0ea5e9);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .title-404 {
            font-size: 1.55rem;
            font-weight: 800;
            color: #0f172a;
            margin-bottom: 12px;
        }
        .desc-404 {
            color: #64748b;
            font-size: 0.98rem;
            line-height: 1.6;
            margin-bottom: 30px;
        }
        .actions-404 {
            display: flex;
            gap: 12px;
            justify-content: center;
            flex-wrap: wrap;
        }
        .btn-primary-404 {
            background: linear-gradient(135deg, #2563eb, #1d4ed8);
            color: #ffffff;
            padding: 13px 24px;
            border-radius: 10px;
            text-decoration: none;
            font-weight: 700;
            font-size: 0.95rem;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            box-shadow: 0 6px 16px rgba(37, 99, 235, 0.25);
            transition: transform 0.15s, box-shadow 0.15s;
        }
        .btn-primary-404:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 22px rgba(37, 99, 235, 0.32);
        }
        .btn-secondary-404 {
            background: #f1f5f9;
            color: #334155;
            padding: 13px 22px;
            border-radius: 10px;
            text-decoration: none;
            font-weight: 700;
            font-size: 0.95rem;
            display: inline-flex;
            align-items: center;
            gap: 8px;
            transition: background 0.15s;
        }
        .btn-secondary-404:hover {
            background: #e2e8f0;
        }
        .footer-404 {
            text-align: center;
            padding: 18px;
            color: #94a3b8;
            font-size: 0.85rem;
        }
        @media (max-width: 480px) {
            .card-404 { padding: 36px 22px; }
            .code-404 { font-size: 3.6rem; }
            .title-404 { font-size: 1.3rem; }
            .btn-primary-404, .btn-secondary-404 { width: 100%; justify-content: center; }
        }
    </style>
</head>
<body>
    <header class="navbar-404">
        <a href="/" class="brand-404">
            <i class="fas fa-tools"></i> Kuxee
        </a>
    </header>

    <main class="main-404">
        <div class="card-404">
            <div class="icon-circle">
                <i class="fas fa-hard-hat"></i>
            </div>
            <div class="code-404">404</div>
            <h1 class="title-404">¡Ups! No encontramos esta página</h1>
            <p class="desc-404">
                La dirección que escribiste no existe, fue movida o el enlace ya no está disponible en Kuxee.
            </p>
            <div class="actions-404">
                <a href="/" class="btn-primary-404">
                    <i class="fas fa-home"></i> Volver al Inicio
                </a>
                <a href="/servicios/" class="btn-secondary-404">
                    <i class="fas fa-search"></i> Explorar Servicios
                </a>
            </div>
        </div>
    </main>

    <footer class="footer-404">
        &copy; 2026 Kuxee · Conectando maestros y clientes en Chile
    </footer>
</body>
</html>"""


def pagina_no_encontrada(request, exception=None):
    return HttpResponseNotFound(HTML_404)


handler404 = 'Kuxee.urls.pagina_no_encontrada'
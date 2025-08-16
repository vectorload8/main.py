# main.py
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
# Adicionado 'wellness' na lista de importação
from routers import athletes, workouts, auth, webhooks, reports, charts, assessments, wellness, exports, imports
from core.db import Base, engine

# Cria as tabelas no Supabase se elas não existirem
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Soma AI Backend API - Completo",
    description="API robusta para gerenciar atletas, treinos, assinaturas, avaliações e bem-estar para o Soma AI.",
    version="1.3.0" # Atualizamos a versão para refletir a nova funcionalidade
)

# Monta o diretório 'static' para servir as imagens dos gráficos
app.mount("/static", StaticFiles(directory="static"), name="static")

# Registra todas as suas "tools" (routers)
app.include_router(auth.router, prefix="/v1/auth", tags=["1. Authentication"])
app.include_router(webhooks.router, prefix="/v1/webhooks", tags=["2. System Webhooks"])
app.include_router(athletes.router, prefix="/v1/athletes", tags=["3. Athletes Management"])
app.include_router(workouts.router, prefix="/v1/workouts", tags=["4. Workouts & Calculations"])
app.include_router(reports.router, prefix="/v1/reports", tags=["5. Reports & Queries"])
app.include_router(charts.router, prefix="/v1/charts", tags=["6. Chart Generation"])
app.include_router(assessments.router, prefix="/v1/assessments", tags=["7. Performance Assessments"])
# --- NOVA ROTA ADICIONADA ---
app.include_router(wellness.router, prefix="/v1/wellness", tags=["8. Wellness Logging"])
app.include_router(exports.router, prefix="/v1/exports", tags=["9. Data Exports"])
app.include_router(imports.router, prefix="/v1/imports", tags=["10. Data Imports"])

@app.get("/", tags=["Root"])
def read_root():
    return {"status": "ok", "message": "Soma AI Backend is running."}

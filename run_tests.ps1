Write-Host "  Ejecutando pruebas UNITARIAS"
Write-Host "==============================="
pytest test/unit --junitxml=report_unit.xml


Write-Host "  Ejecutando pruebas INTEGRACION"
Write-Host "==============================="
pytest test/integration --junitxml=report_integration.xml


Write-Host "  Ejecutando pruebas de SISTEMA"
Write-Host "==============================="
pytest test/system --junitxml=report_system.xml

Write-Host "  Ejecutando TODA la batería"
Write-Host "==============================="
pytest --junitxml=report_total.xml

Write-Host "  Generando cobertura"
Write-Host "==============================="
pytest --cov=app --cov-report=html --cov-report=xml

Write-Host "   PROCESO FINALIZADO "
Write-Host "==============================="

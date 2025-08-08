// JavaScript para o Corretor de Gabaritos - Versão Batch
document.addEventListener('DOMContentLoaded', function() {
    const uploadForm = document.getElementById('uploadForm');
    const loadingPanel = document.getElementById('loadingPanel');
    const resultsPanel = document.getElementById('resultsPanel');
    const errorPanel = document.getElementById('errorPanel');
    const instructionsPanel = document.getElementById('instructionsPanel');
    const processBtn = document.getElementById('processBtn');
    const progressContainer = document.getElementById('progressContainer');
    const progressBar = document.getElementById('progressBar');
    const progressText = document.getElementById('progressText');
    
    // Variáveis para batch processing
    let allResults = [];
    let currentBatch = 0;
    let totalFiles = 0;
    let startTime = 0;

    // Função para mostrar loading
    function showLoading() {
        hideAllPanels();
        loadingPanel.classList.remove('d-none');
        progressContainer.classList.remove('d-none');
        processBtn.disabled = true;
        processBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Processando...';
        startTime = Date.now();
    }

    // Função para esconder loading
    function hideLoading() {
        loadingPanel.classList.add('d-none');
        progressContainer.classList.add('d-none');
        processBtn.disabled = false;
        processBtn.innerHTML = '<i class="fas fa-cogs me-2"></i>Processar Gabaritos';
    }
    
    // Função para atualizar progresso
    function updateProgress(current, total, fileName = '') {
        const percentage = Math.round((current / total) * 100);
        progressBar.style.width = percentage + '%';
        progressBar.textContent = percentage + '%';
        progressText.textContent = `Processando ${current}/${total} arquivos${fileName ? `: ${fileName}` : ''}`;
    }

    // Função para esconder todos os painéis
    function hideAllPanels() {
        resultsPanel.classList.add('d-none');
        errorPanel.classList.add('d-none');
        instructionsPanel.classList.add('d-none');
        loadingPanel.classList.add('d-none');
    }

    // Função para mostrar erro
    function showError(message) {
        hideLoading();
        hideAllPanels();
        errorPanel.classList.remove('d-none');
        document.getElementById('errorMessage').textContent = message;
    }

    // Função para mostrar resultados em lote
    function showBatchResults(results) {
        hideLoading();
        hideAllPanels();
        resultsPanel.classList.remove('d-none');

        const successResults = results.filter(r => r.success);
        const errorResults = results.filter(r => !r.success);
        const endTime = Date.now();
        const processingTime = Math.round((endTime - startTime) / 1000);

        // Atualizar estatísticas gerais
        document.getElementById('batchStats').classList.remove('d-none');
        document.getElementById('filterContainer').classList.remove('d-none');
        document.getElementById('totalFiles').textContent = results.length;
        document.getElementById('successFiles').textContent = successResults.length;
        document.getElementById('errorFiles').textContent = errorResults.length;
        document.getElementById('processingTime').textContent = processingTime + 's';
        document.getElementById('processedCount').textContent = `${results.length} arquivos`;

        // Preencher resultados individuais
        const answersContainer = document.getElementById('answersContainer');
        answersContainer.innerHTML = '';

        results.forEach((result, index) => {
            const resultDiv = document.createElement('div');
            resultDiv.className = 'col-12 mb-3 result-item';
            resultDiv.setAttribute('data-status', result.success ? 'success' : 'error');
            resultDiv.setAttribute('data-search', `${result.filename} ${result.success && result.data ? (result.data.lote || '') + ' ' + (result.data.registration || '') : ''}`);
            
            if (result.success && result.data) {
                // Resultado com sucesso
                resultDiv.innerHTML = `
                    <div class="card border-success">
                        <div class="card-header bg-success text-white d-flex justify-content-between align-items-center">
                            <div>
                                <i class="fas fa-check-circle me-2"></i>
                                <strong>${result.filename}</strong>
                            </div>
                            <div class="text-end">
                                <span class="badge bg-light text-dark">Lote: ${result.data.lote || 'N/A'}</span>
                                <span class="badge bg-light text-dark">Matrícula: ${result.data.registration || 'N/A'}</span>
                            </div>
                        </div>
                        <div class="card-body">
                            <div class="row">
                                ${result.data.answers ? result.data.answers.map((block, blockIndex) => `
                                    <div class="col-md-6 mb-3">
                                        <h6 class="mb-2">Bloco ${blockIndex + 1} (${block.length} questões)</h6>
                                        <div class="answer-grid-small">
                                            ${block.map((answer, qIndex) => {
                                                let className = 'answer-small correct';
                                                let text = answer;
                                                if (answer.includes('Multiple:')) {
                                                    className = 'answer-small multiple';
                                                    text = 'M';
                                                } else if (answer === 'Blank') {
                                                    className = 'answer-small blank';
                                                    text = '-';
                                                }
                                                return `<span class="${className}" title="Q${qIndex + 1}: ${answer}">${text}</span>`;
                                            }).join('')}
                                        </div>
                                    </div>
                                `).join('') : '<div class="col-12">Nenhuma resposta detectada</div>'}
                            </div>
                        </div>
                    </div>
                `;
            } else {
                // Resultado com erro
                resultDiv.innerHTML = `
                    <div class="card border-danger">
                        <div class="card-header bg-danger text-white">
                            <i class="fas fa-exclamation-triangle me-2"></i>
                            <strong>${result.filename}</strong>
                        </div>
                        <div class="card-body">
                            <div class="text-danger">
                                <i class="fas fa-times-circle me-2"></i>
                                ${result.error}
                            </div>
                        </div>
                    </div>
                `;
            }
            
            answersContainer.appendChild(resultDiv);
        });

        // Adicionar CSS para visualização compacta
        if (!document.getElementById('batchStyles')) {
            const style = document.createElement('style');
            style.id = 'batchStyles';
            style.textContent = `
                .answer-grid-small {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(25px, 1fr));
                    gap: 3px;
                    margin-top: 5px;
                }
                .answer-small {
                    background: #f8f9fa;
                    border: 1px solid #dee2e6;
                    border-radius: 3px;
                    padding: 3px 5px;
                    text-align: center;
                    font-size: 0.75rem;
                    font-weight: bold;
                }
                .answer-small.correct { background: #d4edda; border-color: #c3e6cb; color: #155724; }
                .answer-small.multiple { background: #fff3cd; border-color: #ffeaa7; color: #856404; }
                .answer-small.blank { background: #f8d7da; border-color: #f5c6cb; color: #721c24; }
            `;
            document.head.appendChild(style);
        }

        console.log(`📊 Resultados: ${successResults.length} sucessos, ${errorResults.length} erros em ${processingTime}s`);
    }

    // Validação do formulário para múltiplos arquivos
    function validateForm() {
        const fileInput = document.getElementById('pdfFiles');
        
        if (!fileInput.files || fileInput.files.length === 0) {
            showError('Por favor, selecione pelo menos um arquivo PDF.');
            return false;
        }

        const files = Array.from(fileInput.files);
        
        // Validar número máximo de arquivos
        if (files.length > 200) {
            showError('Máximo de 200 arquivos permitidos por processamento.');
            return false;
        }

        // Validar cada arquivo
        for (let i = 0; i < files.length; i++) {
            const file = files[i];
            
            if (file.type !== 'application/pdf') {
                showError(`Arquivo "${file.name}" não é um PDF válido.`);
                return false;
            }

            if (file.size > 10 * 1024 * 1024) { // 10MB por arquivo
                showError(`Arquivo "${file.name}" excede o limite de 10MB.`);
                return false;
            }
        }

        // Validar tamanho total (opcional - limite de 500MB total)
        const totalSize = files.reduce((sum, file) => sum + file.size, 0);
        if (totalSize > 500 * 1024 * 1024) {
            showError('Tamanho total dos arquivos excede 500MB. Reduza a quantidade ou tamanho dos arquivos.');
            return false;
        }

        return true;
    }

    // Função para processar um único arquivo
    async function processeSingleFile(file, params) {
        const formData = new FormData();
        formData.append('files', file);
        formData.append('num_quadrilateros', params.num_quadrilateros);
        formData.append('num_questoes', params.num_questoes);
        formData.append('num_alternativas', params.num_alternativas);

        try {
            const response = await fetch('/process_batch', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || `Erro HTTP: ${response.status}`);
            }

            const data = await response.json();
            return { 
                success: true, 
                filename: file.name, 
                data: data,
                size: file.size 
            };

        } catch (error) {
            return { 
                success: false, 
                filename: file.name, 
                error: error.message,
                size: file.size 
            };
        }
    }

    // Manipulador do envio do formulário para batch processing
    uploadForm.addEventListener('submit', async function(e) {
        e.preventDefault();

        if (!validateForm()) {
            return;
        }

        showLoading();
        allResults = [];

        const fileInput = document.getElementById('pdfFiles');
        const files = Array.from(fileInput.files);
        totalFiles = files.length;

        // Parâmetros de processamento
        const params = {
            num_quadrilateros: document.getElementById('numQuadrilateros').value,
            num_questoes: document.getElementById('numQuestoes').value,
            num_alternativas: document.getElementById('numAlternativas').value
        };

        console.log(`🚀 Iniciando processamento em lote de ${totalFiles} arquivos`);

        // Processar arquivos em paralelo (máximo 5 simultâneos para não sobrecarregar)
        const batchSize = 5;
        let processed = 0;

        for (let i = 0; i < files.length; i += batchSize) {
            const batch = files.slice(i, i + batchSize);
            
            // Processar batch atual
            const batchPromises = batch.map(file => {
                updateProgress(processed, totalFiles, file.name);
                return processeSingleFile(file, params);
            });

            const batchResults = await Promise.all(batchPromises);
            allResults.push(...batchResults);
            
            processed += batch.length;
            updateProgress(processed, totalFiles);
            
            // Pequena pausa entre batches para não sobrecarregar o servidor
            if (i + batchSize < files.length) {
                await new Promise(resolve => setTimeout(resolve, 100));
            }
        }

        console.log(`✅ Processamento concluído: ${allResults.length} arquivos`);
        showBatchResults(allResults);
    });

    // Manipulador de mudança nos arquivos
    document.getElementById('pdfFiles').addEventListener('change', function(e) {
        const files = Array.from(e.target.files);
        const fileCount = document.getElementById('fileCount');
        
        if (files.length > 0) {
            const totalSize = files.reduce((sum, file) => sum + file.size, 0);
            const totalSizeMB = (totalSize / (1024 * 1024)).toFixed(2);
            
            let message = `${files.length} arquivo${files.length > 1 ? 's' : ''} selecionado${files.length > 1 ? 's' : ''} (${totalSizeMB}MB total)`;
            
            if (files.length > 200) {
                message += ' - ⚠️ Máximo 200 arquivos permitidos';
                fileCount.className = 'mt-2 text-danger';
            } else if (totalSize > 500 * 1024 * 1024) {
                message += ' - ⚠️ Tamanho total excede 500MB';
                fileCount.className = 'mt-2 text-warning';
            } else {
                fileCount.className = 'mt-2 text-success';
            }
            
            fileCount.textContent = message;
            console.log(`📁 ${files.length} arquivos selecionados (${totalSizeMB}MB)`);
        } else {
            fileCount.textContent = '';
        }
    });
    
    // Função de filtro para resultados
    function setupFilters() {
        const searchFilter = document.getElementById('searchFilter');
        const statusFilter = document.getElementById('statusFilter');
        
        function applyFilters() {
            const searchTerm = searchFilter.value.toLowerCase();
            const statusFilter = document.getElementById('statusFilter').value;
            const resultItems = document.querySelectorAll('.result-item');
            
            resultItems.forEach(item => {
                const searchData = item.getAttribute('data-search').toLowerCase();
                const status = item.getAttribute('data-status');
                
                const matchesSearch = !searchTerm || searchData.includes(searchTerm);
                const matchesStatus = !statusFilter || status === statusFilter;
                
                if (matchesSearch && matchesStatus) {
                    item.style.display = 'block';
                } else {
                    item.style.display = 'none';
                }
            });
        }
        
        if (searchFilter) searchFilter.addEventListener('input', applyFilters);
        if (statusFilter) statusFilter.addEventListener('change', applyFilters);
    }
    
    // Configurar filtros quando necessário
    setTimeout(setupFilters, 1000);

    // Função para resetar o formulário
    function resetForm() {
        uploadForm.reset();
        hideAllPanels();
        instructionsPanel.classList.remove('d-none');
    }

    // Adicionar botão de reset (opcional)
    window.resetForm = resetForm;

    // Função para download de todos os resultados
    function downloadAllResults() {
        if (!allResults || allResults.length === 0) {
            alert('Nenhum resultado para download');
            return;
        }

        const timestamp = new Date().toISOString();
        const batchResults = {
            timestamp: timestamp,
            summary: {
                total_files: allResults.length,
                successful: allResults.filter(r => r.success).length,
                errors: allResults.filter(r => !r.success).length,
                processing_time_seconds: Math.round((Date.now() - startTime) / 1000)
            },
            results: allResults.map(result => ({
                filename: result.filename,
                file_size_bytes: result.size,
                success: result.success,
                error: result.error || null,
                data: result.success ? {
                    lote: result.data?.lote || null,
                    registration: result.data?.registration || null,
                    answers: result.data?.answers || null
                } : null
            }))
        };

        // Download como JSON
        const jsonBlob = new Blob([JSON.stringify(batchResults, null, 2)], {
            type: 'application/json'
        });

        const jsonUrl = URL.createObjectURL(jsonBlob);
        const jsonLink = document.createElement('a');
        jsonLink.href = jsonUrl;
        jsonLink.download = `batch_results_${timestamp.replace(/[:.]/g, '-')}.json`;
        document.body.appendChild(jsonLink);
        jsonLink.click();
        document.body.removeChild(jsonLink);
        URL.revokeObjectURL(jsonUrl);

        // Download como CSV dos sucessos
        const successResults = allResults.filter(r => r.success && r.data);
        if (successResults.length > 0) {
            let csvContent = 'Arquivo,Lote,Matrícula,Questões_Respondidas,Múltiplas_Marcações,Em_Branco\n';
            
            successResults.forEach(result => {
                if (result.data && result.data.answers) {
                    const totalQuestions = result.data.answers.reduce((total, block) => total + block.length, 0);
                    const answered = result.data.answers.reduce((total, block) => {
                        return total + block.filter(answer => answer !== 'Blank').length;
                    }, 0);
                    const multiple = result.data.answers.reduce((total, block) => {
                        return total + block.filter(answer => answer.includes('Multiple:')).length;
                    }, 0);
                    const blank = totalQuestions - answered;
                    
                    csvContent += `"${result.filename}","${result.data.lote || ''}","${result.data.registration || ''}",${answered},${multiple},${blank}\n`;
                }
            });

            const csvBlob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
            const csvUrl = URL.createObjectURL(csvBlob);
            const csvLink = document.createElement('a');
            csvLink.href = csvUrl;
            csvLink.download = `batch_summary_${timestamp.replace(/[:.]/g, '-')}.csv`;
            document.body.appendChild(csvLink);
            csvLink.click();
            document.body.removeChild(csvLink);
            URL.revokeObjectURL(csvUrl);
        }

        console.log('📥 Downloads iniciados: JSON completo e CSV resumo');
    }

    // Expor função globalmente
    window.downloadAllResults = downloadAllResults;

    // Mostrar instruções inicialmente
    instructionsPanel.classList.remove('d-none');
}); 
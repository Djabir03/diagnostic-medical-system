// Scripts JavaScript pour le système de diagnostic médical

// Variables globales
let isModelLoaded = false;
let currentAnalysis = null;

// Initialisation au chargement de la page
$(document).ready(function() {
    // Initialiser les tooltips Bootstrap
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialiser les popovers Bootstrap
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
    
    // Animations d'entrée
    animateOnScroll();
    
    // Gestion des formulaires
    setupFormValidation();
    
    // Auto-resize des textareas
    autoResizeTextareas();
    
    // Smooth scrolling pour les liens d'ancrage
    setupSmoothScrolling();
});

// Animation au scroll
function animateOnScroll() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
            }
        });
    }, {
        threshold: 0.1
    });
    
    // Observer tous les éléments avec la classe 'animate-on-scroll'
    document.querySelectorAll('.card, .alert, .jumbotron').forEach(el => {
        observer.observe(el);
    });
}

// Configuration de la validation des formulaires
function setupFormValidation() {
    // Validation en temps réel
    $('input, textarea, select').on('input change', function() {
        validateField($(this));
    });
    
    // Validation avant soumission
    $('form').on('submit', function(e) {
        if (!validateForm($(this))) {
            e.preventDefault();
            showNotification('Veuillez corriger les erreurs dans le formulaire', 'warning');
        }
    });
}

// Validation d'un champ
function validateField($field) {
    const value = $field.val().trim();
    const fieldType = $field.attr('type') || $field.prop('tagName').toLowerCase();
    let isValid = true;
    let message = '';
    
    // Règles de validation
    if ($field.prop('required') && !value) {
        isValid = false;
        message = 'Ce champ est requis';
    } else if (fieldType === 'email' && value && !isValidEmail(value)) {
        isValid = false;
        message = 'Adresse email invalide';
    } else if ($field.attr('minlength') && value.length < parseInt($field.attr('minlength'))) {
        isValid = false;
        message = `Minimum ${$field.attr('minlength')} caractères requis`;
    }
    
    // Affichage du feedback
    updateFieldFeedback($field, isValid, message);
    
    return isValid;
}

// Validation d'un formulaire complet
function validateForm($form) {
    let isValid = true;
    
    $form.find('input, textarea, select').each(function() {
        if (!validateField($(this))) {
            isValid = false;
        }
    });
    
    return isValid;
}

// Mise à jour du feedback visuel d'un champ
function updateFieldFeedback($field, isValid, message) {
    const $parent = $field.closest('.mb-3, .form-group');
    const $feedback = $parent.find('.invalid-feedback');
    
    if (isValid) {
        $field.removeClass('is-invalid').addClass('is-valid');
        $feedback.hide();
    } else {
        $field.removeClass('is-valid').addClass('is-invalid');
        if ($feedback.length === 0) {
            $parent.append(`<div class="invalid-feedback">${message}</div>`);
        } else {
            $feedback.text(message).show();
        }
    }
}

// Validation d'email
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

// Auto-resize des textareas
function autoResizeTextareas() {
    $('textarea').each(function() {
        this.setAttribute('style', 'height:' + (this.scrollHeight) + 'px;overflow-y:hidden;');
    }).on('input', function() {
        this.style.height = 'auto';
        this.style.height = (this.scrollHeight) + 'px';
    });
}

// Smooth scrolling
function setupSmoothScrolling() {
    $('a[href*="#"]:not([href="#"])').click(function() {
        if (location.pathname.replace(/^\//, '') == this.pathname.replace(/^\//, '') && location.hostname == this.hostname) {
            var target = $(this.hash);
            target = target.length ? target : $('[name=' + this.hash.slice(1) + ']');
            if (target.length) {
                $('html, body').animate({
                    scrollTop: target.offset().top - 100
                }, 1000);
                return false;
            }
        }
    });
}

// Système de notifications
function showNotification(message, type = 'info', duration = 5000) {
    const alertClass = `alert-${type}`;
    const iconClass = getIconForType(type);
    
    const notificationHtml = `
        <div class="alert ${alertClass} alert-dismissible fade show notification-alert" role="alert" style="position: fixed; top: 20px; right: 20px; z-index: 9999; min-width: 300px;">
            <i class="${iconClass} me-2"></i>
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        </div>
    `;
    
    $('body').append(notificationHtml);
    
    // Auto-remove après la durée spécifiée
    if (duration > 0) {
        setTimeout(() => {
            $('.notification-alert').fadeOut(function() {
                $(this).remove();
            });
        }, duration);
    }
}

// Icônes pour les types de notifications
function getIconForType(type) {
    const icons = {
        'success': 'fas fa-check-circle',
        'warning': 'fas fa-exclamation-triangle',
        'danger': 'fas fa-times-circle',
        'info': 'fas fa-info-circle',
        'primary': 'fas fa-info-circle'
    };
    return icons[type] || icons['info'];
}

// Utilitaires pour les requêtes AJAX
function makeAjaxRequest(url, method = 'GET', data = null, options = {}) {
    const defaultOptions = {
        url: url,
        method: method,
        dataType: 'json',
        timeout: 30000,
        beforeSend: function() {
            showLoadingState();
        },
        complete: function() {
            hideLoadingState();
        }
    };
    
    if (data) {
        if (method === 'POST' || method === 'PUT') {
            defaultOptions.contentType = 'application/json';
            defaultOptions.data = JSON.stringify(data);
        } else {
            defaultOptions.data = data;
        }
    }
    
    return $.ajax($.extend(defaultOptions, options));
}

// Affichage de l'état de chargement
function showLoadingState() {
    $('body').addClass('loading');
    
    // Ajouter un overlay de chargement si nécessaire
    if ($('#loading-overlay').length === 0) {
        const loadingOverlay = `
            <div id="loading-overlay" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.1); z-index: 9998; display: flex; align-items: center; justify-content: center;">
                <div class="spinner-border text-primary" role="status">
                    <span class="visually-hidden">Chargement...</span>
                </div>
            </div>
        `;
        $('body').append(loadingOverlay);
    }
}

// Masquage de l'état de chargement
function hideLoadingState() {
    $('body').removeClass('loading');
    $('#loading-overlay').remove();
}

// Formatage des données
function formatPercentage(value, decimals = 1) {
    return (value * 100).toFixed(decimals) + '%';
}

function formatNumber(value, decimals = 0) {
    return value.toLocaleString('fr-FR', {
        minimumFractionDigits: decimals,
        maximumFractionDigits: decimals
    });
}

function formatDate(date, format = 'short') {
    const options = {
        short: { year: 'numeric', month: 'short', day: 'numeric' },
        long: { year: 'numeric', month: 'long', day: 'numeric', hour: '2-digit', minute: '2-digit' },
        time: { hour: '2-digit', minute: '2-digit' }
    };
    
    return new Date(date).toLocaleDateString('fr-FR', options[format] || options.short);
}

// Utilitaires pour le stockage local
function saveToLocalStorage(key, data) {
    try {
        localStorage.setItem(key, JSON.stringify(data));
        return true;
    } catch (e) {
        console.error('Erreur lors de la sauvegarde:', e);
        return false;
    }
}

function loadFromLocalStorage(key, defaultValue = null) {
    try {
        const data = localStorage.getItem(key);
        return data ? JSON.parse(data) : defaultValue;
    } catch (e) {
        console.error('Erreur lors du chargement:', e);
        return defaultValue;
    }
}

function removeFromLocalStorage(key) {
    try {
        localStorage.removeItem(key);
        return true;
    } catch (e) {
        console.error('Erreur lors de la suppression:', e);
        return false;
    }
}

// Utilitaires pour les tableaux
function createDataTable(containerId, data, columns, options = {}) {
    const defaultOptions = {
        responsive: true,
        pageLength: 10,
        language: {
            url: '//cdn.datatables.net/plug-ins/1.11.5/i18n/fr-FR.json'
        }
    };
    
    const tableOptions = $.extend(defaultOptions, options);
    
    // Créer le tableau HTML
    let tableHtml = '<table class="table table-striped table-hover" id="' + containerId + '_table">';
    
    // En-têtes
    tableHtml += '<thead class="table-dark"><tr>';
    columns.forEach(col => {
        tableHtml += `<th>${col.title}</th>`;
    });
    tableHtml += '</tr></thead>';
    
    // Corps du tableau
    tableHtml += '<tbody>';
    data.forEach(row => {
        tableHtml += '<tr>';
        columns.forEach(col => {
            const value = col.render ? col.render(row[col.data], row) : row[col.data];
            tableHtml += `<td>${value}</td>`;
        });
        tableHtml += '</tr>';
    });
    tableHtml += '</tbody></table>';
    
    // Insérer le tableau
    $('#' + containerId).html(tableHtml);
    
    // Initialiser DataTables si disponible
    if ($.fn.DataTable) {
        return $('#' + containerId + '_table').DataTable(tableOptions);
    }
    
    return null;
}

// Utilitaires pour les graphiques
function createProgressBar(containerId, value, max = 100, options = {}) {
    const percentage = (value / max) * 100;
    const defaultOptions = {
        animated: true,
        striped: false,
        color: 'primary',
        showLabel: true,
        height: '20px'
    };
    
    const opts = $.extend(defaultOptions, options);
    
    let progressHtml = `
        <div class="progress" style="height: ${opts.height};">
            <div class="progress-bar ${opts.animated ? 'progress-bar-animated' : ''} ${opts.striped ? 'progress-bar-striped' : ''} bg-${opts.color}" 
                 role="progressbar" 
                 style="width: ${percentage}%"
                 aria-valuenow="${value}" 
                 aria-valuemin="0" 
                 aria-valuemax="${max}">
    `;
    
    if (opts.showLabel) {
        progressHtml += `${percentage.toFixed(1)}%`;
    }
    
    progressHtml += '</div></div>';
    
    $('#' + containerId).html(progressHtml);
}

// Utilitaires pour la gestion des erreurs
function handleAjaxError(xhr, textStatus, errorThrown) {
    let message = 'Une erreur est survenue';
    
    if (xhr.responseJSON && xhr.responseJSON.error) {
        message = xhr.responseJSON.error;
    } else if (textStatus === 'timeout') {
        message = 'Délai d\'attente dépassé';
    } else if (textStatus === 'abort') {
        message = 'Requête annulée';
    } else if (xhr.status === 0) {
        message = 'Erreur de connexion au serveur';
    } else if (xhr.status >= 500) {
        message = 'Erreur interne du serveur';
    } else if (xhr.status >= 400) {
        message = 'Erreur de requête';
    }
    
    showNotification(message, 'danger');
    console.error('Erreur AJAX:', textStatus, errorThrown, xhr);
}

// Configuration globale des requêtes AJAX
$.ajaxSetup({
    error: handleAjaxError,
    timeout: 30000
});

// Utilitaires pour l'export de données
function exportToCSV(data, filename = 'export.csv') {
    const csvContent = convertToCSV(data);
    downloadFile(csvContent, filename, 'text/csv');
}

function convertToCSV(data) {
    if (!data || data.length === 0) return '';
    
    const headers = Object.keys(data[0]);
    const csvRows = [];
    
    // En-têtes
    csvRows.push(headers.join(','));
    
    // Données
    data.forEach(row => {
        const values = headers.map(header => {
            const value = row[header];
            return typeof value === 'string' ? `"${value.replace(/"/g, '""')}"` : value;
        });
        csvRows.push(values.join(','));
    });
    
    return csvRows.join('\n');
}

function downloadFile(content, filename, mimeType) {
    const blob = new Blob([content], { type: mimeType });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}

// Utilitaires pour l'impression
function printElement(elementId) {
    const element = document.getElementById(elementId);
    if (!element) {
        showNotification('Élément à imprimer non trouvé', 'warning');
        return;
    }
    
    const printWindow = window.open('', '_blank');
    printWindow.document.write(`
        <!DOCTYPE html>
        <html>
        <head>
            <title>Impression</title>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; }
                .no-print { display: none !important; }
                @media print {
                    .btn, .navbar, .footer { display: none !important; }
                }
            </style>
        </head>
        <body>
            ${element.outerHTML}
        </body>
        </html>
    `);
    printWindow.document.close();
    
    setTimeout(() => {
        printWindow.print();
        printWindow.close();
    }, 500);
}

// Initialisation des événements globaux
$(window).on('scroll', function() {
    // Bouton retour en haut
    if ($(this).scrollTop() > 300) {
        if ($('#back-to-top').length === 0) {
            $('body').append(`
                <button id="back-to-top" class="btn btn-primary" style="position: fixed; bottom: 20px; right: 20px; z-index: 9999; border-radius: 50%; width: 50px; height: 50px;">
                    <i class="fas fa-arrow-up"></i>
                </button>
            `);
            
            $('#back-to-top').click(function() {
                $('html, body').animate({ scrollTop: 0 }, 500);
            });
        }
    } else {
        $('#back-to-top').remove();
    }
});

// Gestion des raccourcis clavier
$(document).keydown(function(e) {
    // Ctrl+S pour sauvegarder (empêcher le comportement par défaut)
    if (e.ctrlKey && e.which === 83) {
        e.preventDefault();
        showNotification('Sauvegarde automatique activée', 'info', 2000);
    }
    
    // Échap pour fermer les modals
    if (e.which === 27) {
        $('.modal').modal('hide');
    }
});

// Fonction d'initialisation finale
function initializeApp() {
    console.log('Application initialisée');
    showNotification('Système de diagnostic médical prêt', 'success', 3000);
}

// Appeler l'initialisation quand tout est prêt
$(window).on('load', function() {
    setTimeout(initializeApp, 500);
});
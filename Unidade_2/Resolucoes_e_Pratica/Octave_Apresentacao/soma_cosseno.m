% =========================================================================
% soma_cosseno.m  -  TEC 412 Sinais e Sistemas
%
% Mostrar que o somatorio de x[n] = A*cos(w0*n + phi), com w0 = 2*pi/N,
% sobre UM periodo (n = 0, 1, ..., N-1) vale ZERO, e plotar o sinal.
%
% Entradas digitadas na hora: A (amplitude), N (numero de amostras = periodo)
% e phi (fase em radianos). A frequencia w0 NAO e digitada: w0 = 2*pi/N.
% =========================================================================

clear; clc; close all;

% ---- 1) Parametros digitados pelo usuario --------------------------------
A   = input('Amplitude A: ');
N   = input('Numero de amostras N (inteiro, N >= 2): ');
phi = input('Fase phi em radianos (pode digitar pi/9, -pi/4, ...): ');

% Com N = 1 temos w0 = 2*pi e x[0] = A*cos(phi): a soma NAO e zero.
% Por isso a prova (e o codigo) exige N inteiro e N >= 2.
if N < 2 || N ~= fix(N)
  error('N precisa ser inteiro e N >= 2 (com N = 1 a soma vale A*cos(phi)).');
end

% ---- 2) Frequencia angular: N amostras = exatamente 1 periodo -------------
w0 = 2*pi/N;                      % rad/amostra

% ---- 3) Sinal em um periodo e o somatorio ---------------------------------
n    = 0:N-1;
x    = A*cos(w0*n + phi);
soma = sum(x);
parcial = cumsum(x);              % soma acumulada x[0] + ... + x[k]

fprintf('\nx[n] = A*cos(w0*n + phi)\n');
fprintf('A = %g | N = %d | phi = %.4f rad | w0 = 2*pi/%d = %.4f rad/amostra\n\n', ...
        A, N, phi, N, w0);
fprintf('  n |     x[n]     | soma acumulada\n');
fprintf('----+--------------+---------------\n');
for k = 1:N
  fprintf('%3d | %12.6f | %12.6f\n', n(k), x(k), parcial(k));
end
fprintf('\nSOMATORIO  sum_{n=0}^{N-1} x[n] = %.3e\n', soma);

if abs(soma) < 1e-10*max(1, abs(A))
  fprintf('=> soma = 0  (o valor ~1e-16 e so arredondamento de ponto flutuante)\n\n');
else
  fprintf('=> soma diferente de zero\n\n');
end

% ---- 4) Graficos -----------------------------------------------------------
% Mostra 3 periodos (n = -N ... 2N-1) para evidenciar a periodicidade;
% o periodo que foi somado (n = 0 ... N-1) fica destacado em azul.
n_tot = -N:(2*N - 1);
x_tot = A*cos(w0*n_tot + phi);
t     = linspace(-N, 2*N - 1, 2000);            % envoltoria continua (so guia visual)

fig = figure('Name', 'Somatorio do cosseno discreto', 'Position', [100 100 1000 700]);

subplot(2, 1, 1);
plot(t, A*cos(w0*t + phi), ':', 'Color', [0.6 0.6 0.6], 'LineWidth', 1); hold on;
stem(n_tot, x_tot, 'Color', [0.6 0.6 0.6], 'MarkerEdgeColor', [0.6 0.6 0.6], 'MarkerFaceColor', [0.85 0.85 0.85]);
stem(n, x, 'Color', [0.15 0.39 0.92], 'LineWidth', 2, 'MarkerEdgeColor', [0.15 0.39 0.92], 'MarkerFaceColor', [0.15 0.39 0.92]);
plot([n_tot(1)-0.5, n_tot(end)+0.5], [0 0], 'k-');
grid on;
xlim([n_tot(1)-0.5, n_tot(end)+0.5]);
ylim([-1.25 1.25]*max(abs(A), eps));
xlabel('n');
ylabel('x[n]');
title(sprintf('x[n] = %g cos(2\\pi n/%d + %.3f)   (azul: periodo somado, n = 0 ... %d)', ...
              A, N, phi, N-1));

subplot(2, 1, 2);
stem(n, parcial, 'Color', [0.86 0.15 0.15], 'LineWidth', 2, 'MarkerEdgeColor', [0.86 0.15 0.15], 'MarkerFaceColor', [0.86 0.15 0.15]); hold on;
plot([-0.5, N-0.5], [0 0], 'k-');
grid on;
xlim([-0.5, N-0.5]);
lim = max(abs(parcial)); if lim < eps, lim = 1; end
ylim([-1.25 1.25]*lim);
xlabel('k');
ylabel('S[k] = x[0] + ... + x[k]');
title(sprintf('Soma acumulada: termina em S[N-1] = %.2e  (soma = 0)', soma));

print(fig, 'soma_cosseno.png', '-dpng', '-r150');
fprintf('Grafico salvo em soma_cosseno.png\n');

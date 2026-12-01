% =========================================================================
% resposta_frequencia.m  -  TEC 412 Sinais e Sistemas
%
% Exercicio: calcular a resposta em frequencia do sistema cuja resposta
% impulsiva e   h[n] = 1, 0 <= n <= N-1   e   h[n] = 0 caso contrario.
%
%   H(e^{jW}) = sum_{n=0}^{N-1} e^{-jWn}
%             = e^{-jW(N-1)/2} * sin(W*N/2) / sin(W/2)
%
% Grafico de modulo e fase com o eixo em W (rad/amostra) de -4*pi a 4*pi,
% para mostrar que H(e^{jW}) se repete a cada 2*pi.
% =========================================================================

clear; clc; close all;

% ---- 1) Parametro digitado e malha de frequencia --------------------------
N = input('Comprimento do pulso N (h[n] = 1 para 0 <= n <= N-1): ');
if N < 1 || N ~= fix(N)
  error('N precisa ser inteiro e N >= 1.');
end

num_pontos = 8001;                          % passo = 8*pi/8000 = pi/1000:
Omega = linspace(-4*pi, 4*pi, num_pontos);  % a malha passa por todo multiplo de pi

% ---- 2) Resposta impulsiva h[n] (para o grafico) --------------------------
margem = 3;                                 % 3 amostras extras de cada lado so para
n_plot = (-margem):(N - 1 + margem);        % MOSTRAR que h[n] = 0 fora de 0..N-1
h_plot = double(n_plot >= 0 & n_plot <= N - 1);

% ---- 3) DTFT pela definicao: H = sum_{n=0}^{N-1} 1 * e^{-jWn} -------------
H_soma = zeros(size(Omega));
for n = 0:(N - 1)
  H_soma = H_soma + exp(-1j * Omega * n);
end

% ---- 4) DTFT pela formula fechada -----------------------------------------
% A(W) = sin(W*N/2)/sin(W/2) e 0/0 em W = 2*pi*m; ali usamos o limite
% (L'Hopital): N*cos((N-1)*W/2) = N*(-1)^(m(N-1)).
sin_meio = sin(Omega / 2);
regular  = abs(sin_meio) > 1e-12;
A_real   = zeros(size(Omega));
A_real(regular)  = sin(Omega(regular) * N / 2) ./ sin_meio(regular);
A_real(~regular) = N * cos((N - 1) * Omega(~regular) / 2);
H_fechada = A_real .* exp(-1j * Omega * (N - 1) / 2);

% ---- 5) Verificacao numerica no console -----------------------------------
passo_2pi   = round(2*pi / (Omega(2) - Omega(1)));      % 2*pi = 2000 passos
erro_formula = max(abs(H_soma - H_fechada));
erro_periodo = max(abs(H_soma(1+passo_2pi:end) - H_soma(1:end-passo_2pi)));

fprintf('\n=== Resposta em frequencia do pulso retangular (N = %d) ===\n', N);
fprintf('|H(e^{j0})| = %.4f   (deve ser N = %d)\n', abs(H_soma(Omega == 0 | abs(Omega) < 1e-12)), N);
fprintf('Primeiro zero em W = 2*pi/N = %.4f rad\n', 2*pi/N);
fprintf('max |H_soma - H_fechada|         = %.3e  (definicao = formula fechada)\n', erro_formula);
fprintf('max |H(W + 2*pi) - H(W)|         = %.3e  (H e periodica com periodo 2*pi)\n\n', erro_periodo);

% ---- 6) Modulo e fase -------------------------------------------------------
mag  = abs(H_soma);
fase = angle(H_soma);                       % angulo principal em (-pi, pi]
fase(mag < 1e-9) = NaN;                     % fase indefinida onde |H| = 0
salto = [false, abs(diff(fase)) > pi/2];    % quebra a linha nos saltos (+-pi, 2*pi)
fase(salto) = NaN;                          % para nao desenhar riscos verticais

% Zeros: W = 2*pi*k/N com k NAO multiplo de N; picos |H| = N em W = 2*pi*m
k = -2*N:2*N;
k = k(mod(k, N) ~= 0);
W_zeros = 2*pi*k/N;
W_picos = 2*pi*(-2:2);

% ---- 7) Graficos ------------------------------------------------------------
ticks  = (-4:4)*pi;
rotulos = {'-4\pi','-3\pi','-2\pi','-\pi','0','\pi','2\pi','3\pi','4\pi'};

fig = figure('Name', sprintf('Pulso retangular N = %d', N), 'Position', [100 100 1100 850]);

subplot(3, 1, 1);
stem(n_plot, h_plot, 'LineWidth', 2, 'Color', [0.15 0.39 0.92], 'MarkerEdgeColor', [0.15 0.39 0.92], 'MarkerFaceColor', [0.15 0.39 0.92]); hold on;
plot([n_plot(1)-0.5, n_plot(end)+0.5], [0 0], 'k-');
grid on;
xlim([n_plot(1)-0.5, n_plot(end)+0.5]); ylim([-0.25 1.4]);
set(gca, 'XTick', n_plot);
xlabel('n'); ylabel('h[n]');
title(sprintf('Resposta impulsiva: h[n] = 1 para 0 \\leq n \\leq %d  (N = %d)', N-1, N));

subplot(3, 1, 2);
patch([-pi pi pi -pi], [0 0 1.15*N 1.15*N], [0.92 0.95 1], 'EdgeColor', 'none'); hold on;
plot(Omega, mag, 'LineWidth', 2.2, 'Color', [0.15 0.39 0.92]);
plot(Omega, abs(H_fechada), '--', 'LineWidth', 1.2, 'Color', [0.86 0.15 0.15]);
plot(W_zeros, zeros(size(W_zeros)), 'ko', 'MarkerSize', 4, 'MarkerFaceColor', 'w');
plot(W_picos, N*ones(size(W_picos)), 'k^', 'MarkerSize', 5, 'MarkerFaceColor', 'k');
grid on; set(gca, 'Layer', 'top');
xlim([-4*pi 4*pi]); ylim([0 1.15*N]);
set(gca, 'XTick', ticks, 'XTickLabel', rotulos);
xlabel('\Omega (rad/amostra)'); ylabel('|H(e^{j\Omega})|');
title('Modulo |H(e^{j\Omega})| = |sen(\OmegaN/2) / sen(\Omega/2)|   (faixa azul: periodo -\pi a \pi)');
legend('periodo [-\pi, \pi]', 'somatorio da DTFT', 'formula fechada', ...
       'zeros 2\pik/N', 'picos = N', 'Location', 'eastoutside');

subplot(3, 1, 3);
patch([-pi pi pi -pi], [-1.15 -1.15 1.15 1.15]*pi, [0.92 0.95 1], 'EdgeColor', 'none'); hold on;
plot(Omega, fase, 'LineWidth', 1.8, 'Color', [0.09 0.64 0.29]);
grid on; set(gca, 'Layer', 'top');
xlim([-4*pi 4*pi]); ylim([-1.15 1.15]*pi);
set(gca, 'XTick', ticks, 'XTickLabel', rotulos, ...
         'YTick', [-pi -pi/2 0 pi/2 pi], 'YTickLabel', {'-\pi','-\pi/2','0','\pi/2','\pi'});
xlabel('\Omega (rad/amostra)'); ylabel('\angle H(e^{j\Omega}) (rad)');
title('Fase \angle H(e^{j\Omega}) = -\Omega(N-1)/2  (+\pi onde sen(\OmegaN/2)/sen(\Omega/2) < 0)');
legend('periodo [-\pi, \pi]', 'fase', 'Location', 'eastoutside');

print(fig, 'resposta_frequencia.png', '-dpng', '-r150');
fprintf('Grafico salvo em resposta_frequencia.png\n');

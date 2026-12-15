function problema_14_21()
  % Problema 14.21 (Alexander y Sadiku, 3.ª ed., sección 14.4): diagrama de Bode con un cuadrático de raíces reales.
  % H = s(s + 20)/((s + 1)(s² + 60s + 400)); s² + 60s + 400 = (s + 30 − √500)(s + 30 + √500).
  k = 20 / (1 * 400);
  n0 = 1;
  simples = [1.0 -1; 30 - sqrt(500) -1; 20.0 1; 30 + sqrt(500) -1];   % filas [z n]
  cuad = zeros(0, 3);   % filas [ωn ζ n]

  esquinas = sort([simples(:, 1); cuad(:, 1)])';
  baja = 90 * n0 + 180 * (k < 0);   % fase en ω → 0
  alta = baja + 90 * sum(simples(:, 2)) + 180 * sum(cuad(:, 3));
  modulos = zeros(size(esquinas));
  fases = zeros(size(esquinas));
  for i = 1:numel(esquinas)
    modulos(i) = 20 * log10(abs(h(esquinas(i), k, n0, simples, cuad)));
    fases(i) = fase(esquinas(i), k, n0, simples, cuad);
  end
  printf('forma estándar = %s\n', forma_estandar(k, n0, simples, cuad, 'j\omega'));
  printf('esquinas = %s rad/s\n', lista(esquinas));
  printf('pendientes de la asíntota = %s dB/década\n', lista(pendientes(n0, simples, cuad)));
  printf('|H| en las esquinas = %s dB\n', lista(modulos));
  printf('fase en las esquinas = %s °\n', lista(fases));
  printf('fase en ω → 0 y en ω → ∞ = %s °\n', lista([baja alta]));
end

function t = numero(x)
  % Número con 4 cifras significativas, en KaTeX (1.5e+08 se escribe 1.5\times 10^{8}).
  if abs(x) < 1e-12
    t = '0';
    return
  end
  t = sprintf('%.4g', x);
  k = strfind(t, 'e');
  if ~isempty(k)
    t = sprintf('%s\\times 10^{%d}', t(1:k - 1), str2double(t(k + 1:end)));
  end
end

function t = forma_estandar(k, n0, simples, cuad, var)
  % La forma estándar en KaTeX, como la página de respuestas.
  arriba = {};
  abajo = {};
  if n0 ~= 0
    texto = var;
    if abs(n0) ~= 1
      texto = ['(' var ')'];
    end
    [arriba, abajo] = poner(arriba, abajo, texto, n0);
  end
  for i = 1:size(simples, 1)
    texto = ['(1 + ' var '/' numero(simples(i, 1)) ')'];
    if simples(i, 1) == 1
      texto = ['(1 + ' var ')'];
    end
    [arriba, abajo] = poner(arriba, abajo, texto, simples(i, 2));
  end
  for i = 1:size(cuad, 1)
    lineal = numero(2 * cuad(i, 2) / cuad(i, 1));
    if strcmp(lineal, '1')
      lineal = '';
    end
    cuadrado = [var '/' numero(cuad(i, 1))];
    if strcmp(numero(cuad(i, 1)), '1')
      cuadrado = var;
    end
    texto = ['\left[1 + j' lineal '\omega + (' cuadrado ')^{2}\right]'];
    [arriba, abajo] = poner(arriba, abajo, texto, cuad(i, 3));
  end
  kt = numero(k);
  if abs(k - 1) < 1e-12 && (~isempty(arriba) || ~isempty(abajo))
    kt = '';
  end
  numerador = [kt strjoin(arriba, '')];
  if isempty(numerador)
    numerador = '1';
  end
  t = ['$' numerador '$'];
  if ~isempty(abajo)
    t = ['$\frac{' numerador '}{' strjoin(abajo, '') '}$'];
  end
end

function [arriba, abajo] = poner(arriba, abajo, texto, n)
  % Agrega un factor arriba (n > 0) o abajo (n < 0), con su exponente si |n| > 1.
  if abs(n) ~= 1
    texto = sprintf('%s^{%d}', texto, abs(n));
  end
  if n > 0
    arriba{end + 1} = texto;
  else
    abajo{end + 1} = texto;
  end
end

function v = h(w, k, n0, simples, cuad)
  % H(jω) en la forma estándar; simples: filas [z n]; cuad: filas [ωn ζ n] (n < 0 para los polos).
  jw = 1i * w;
  v = k * jw^n0;
  for i = 1:size(simples, 1)
    v = v * (1 + jw / simples(i, 1))^simples(i, 2);
  end
  for i = 1:size(cuad, 1)
    v = v * (1 + 2i * cuad(i, 2) * w / cuad(i, 1) + (jw / cuad(i, 1))^2)^cuad(i, 3);
  end
end

function f = fase(w, k, n0, simples, cuad)
  % Fase de H(jω) en grados, continua desde ω → 0 (sin saltos de 360°).
  f = 90 * n0 + 180 * (k < 0);
  for i = 1:size(simples, 1)
    f = f + simples(i, 2) * atan(w / simples(i, 1)) * 180 / pi;
  end
  for i = 1:size(cuad, 1)
    f = f + cuad(i, 3) * atan2(2 * cuad(i, 2) * w / cuad(i, 1), 1 - (w / cuad(i, 1))^2) * 180 / pi;
  end
end

function p = pendientes(n0, simples, cuad)
  % Pendiente de la asíntota en cada tramo, en dB/década: ±20 por cada cero o polo simple.
  [~, ~, j] = unique([simples(:, 1); cuad(:, 1)]);
  p = cumsum([20 * n0; accumarray(j, [20 * simples(:, 2); 40 * cuad(:, 3)])])';
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end

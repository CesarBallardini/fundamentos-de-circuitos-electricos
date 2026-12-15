function problema_14_92()
  % Problema 14.92 (Alexander y Sadiku, 3.ª ed., sección 14.10): máximo y media potencia de la red del problema 14.46.
  % H = s/(2s² + 4s + 2); máximo de |H| y cruces con máximo/√2, en x = ω².
  num = [1 0];
  den = [2 4 2];
  omega_max = maximos(num, den);
  maximo = abs(polyval(num, 1i * omega_max) / polyval(den, 1i * omega_max));
  w = cruces(num, den, maximo / sqrt(2));
  printf('ω del máximo = %.6g rad/s\n', omega_max);
  printf('|H| máximo = %.6g Ω\n', maximo);
  printf('ω1 = %.6g rad/s\n', w(1));
  printf('ω2 = %.6g rad/s\n', w(2));
end

function p = escalado(p, w)
  % Los coeficientes de p(w·u) en potencias de u: el de s^k se multiplica por w^k.
  p = p .* w .^ (numel(p) - 1:-1:0);
end

function m = modulo2(p)
  % |p(jω)|² como polinomio en x = ω²: p(s)·p(−s), con s² = −x.
  q = fliplr(conv(p, p .* (-1) .^ (numel(p) - 1:-1:0)));
  pares = q(1:2:end);   % coeficientes de s^0, s^2, s^4…
  m = fliplr(pares .* (-1) .^ (0:numel(pares) - 1));
end

function c = restar(a, b)
  % a − b, con los polinomios alineados por el término independiente.
  n = max(numel(a), numel(b));
  c = [zeros(1, n - numel(a)), a] - [zeros(1, n - numel(b)), b];
end

function x = positivas(r)
  % Las raíces reales y positivas, ordenadas.
  x = sort(real(r(abs(imag(r)) < 1e-9 * abs(r) & real(r) > 0)))';
end

function w = maximos(num, den)
  % Pulsaciones de los máximos locales de |H|: donde la derivada de |N|²/|D|² en x = ω² pasa de + a −.
  e = abs(den(end) / den(1))^(1 / (numel(den) - 1));
  n2 = modulo2(escalado(num, e));
  d2 = modulo2(escalado(den, e));
  d = restar(conv(polyder(n2), d2), conv(n2, polyder(d2)));
  x = positivas(roots(d));
  x = x(polyval(d, x * (1 - 1e-6)) > 0 & polyval(d, x * (1 + 1e-6)) < 0);
  w = e * sqrt(x);
end

function w = cruces(num, den, nivel)
  % Pulsaciones donde |H| = nivel: raíces positivas de |N|² − nivel²·|D|² en x = ω².
  e = abs(den(end) / den(1))^(1 / (numel(den) - 1));
  n2 = modulo2(escalado(num, e));
  d2 = modulo2(escalado(den, e));
  w = e * sqrt(positivas(roots(restar(n2, nivel^2 * d2))));
end

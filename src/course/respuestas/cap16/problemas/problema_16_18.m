function problema_16_18()
  % Problema 16.18 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): pulso rectangular sobre un filtro LC.
  num = 3;                           % F(s) = 3/[s(s^2 + 0.5s + 1)]; Vo(s) = F(s)(1 - e^(-s))
  den = conv([1 0], [1 0.5 1]);
  vo1 = inversa(num, den, 0.5);                                  % t < 1: sólo f(t)
  vo2 = inversa(num, den, 2) - inversa(num, den, 1);             % t > 1: f(t) - f(t - 1)
  printf('a) Vs(s) = %s V·s\n', '$\frac{3}{s} - \frac{3}{s}e^{-s}$');
  printf('b) Vo(s) = %s V·s\n', '$\frac{3}{s(s^{2} + 0.5s + 1)} - \frac{3}{s(s^{2} + 0.5s + 1)}e^{-s}$');
  printf('b) vo(t) = %s V\n', '$[3 - e^{-0.25t}(3\cos(0.9682t) + 0.7746\sin(0.9682t))]\,u(t) + [-3 + e^{-0.25(t - 1)}(3\cos(0.9682(t - 1)) + 0.7746\sin(0.9682(t - 1)))]\,u(t - 1)$');
  printf('b) vo(0.5 s) = %.6g V\n', vo1);
  printf('b) vo(2 s) = %.6g V\n', vo2);
end

function f = inversa(num, den, t)
  % Valor en t > 0 de la inversa de N(s)/D(s), por fracciones parciales (sin los impulsos de la parte entera).
  % residue da los residuos r y los polos p; un polo repetido aparece seguido, con r/(s - p)^m para
  % m = 1, 2, ..., que en el tiempo es r t^(m-1)/(m-1)! e^(pt).
  [r, p] = residue(num, den);
  f = 0;
  m = 1;
  for k = 1:numel(p)
    if k > 1 && abs(p(k) - p(k - 1)) < 1e-6 * max(1, abs(p(k)))
      m = m + 1;
    else
      m = 1;
    end
    f = f + r(k) * t^(m - 1) / factorial(m - 1) * exp(p(k) * t);
  end
  f = real(f);
end

function ejemplo_16_1()
  % Ejemplo 16.1 (Alexander y Sadiku, 3.ª ed., sección 16.2, p. 719): un RLC con escalón, por fracciones parciales.
  % Nodo superior en s: Vo(s) = 3/(s^2 + 8s + 18), polos -4 +- j sqrt(2).
  % Respuesta del libro: vo(t) = (3/sqrt(2)) e^(-4t) sen(sqrt(2) t) V.
  num = 3;                        % Vo(s) = 3/(s^2 + 8s + 18)
  den = [1 8 18];
  r = roots(den);
  p = r(imag(r) > 0);             % el polo -4 + j sqrt(2)
  K = residuo(num, den, p);
  printf('alfa = %.6g 1/s\n', -real(p));
  printf('omega = %.6g rad/s\n', imag(p));
  printf('amplitud = %.6g V\n', 2 * abs(K));
  printf('vo(0.5 s) = %.6g V\n', inversa(num, den, 0.5));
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

function k = residuo(num, den, p)
  % Residuo de N(s)/D(s) en un polo simple p: N(p)/D'(p).
  k = polyval(num, p) / polyval(polyder(den), p);
end

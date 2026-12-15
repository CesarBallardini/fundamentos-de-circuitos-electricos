function ejemplo_16_2()
  % Ejemplo 16.2 (Alexander y Sadiku, 3.ª ed., sección 16.2, p. 720): capacitor cargado, fuente exponencial e impulso.
  % Nodo superior en s: 10/(s + 1) + 25 = (s + 2) Vo, Vo(s) = (25s + 35)/[(s + 1)(s + 2)].
  % Respuesta del libro: vo(t) = (10e^(-t) + 15e^(-2t)) u(t) V.
  num = [0 10] + 25 * [1 1];          % 10 + 25(s + 1) = 25s + 35
  den = conv([1 1], [1 2]);
  printf('A = %.6g V\n', residuo(num, den, -1));
  printf('B = %.6g V\n', residuo(num, den, -2));
  printf('vo(0+) = %.6g V\n', num(1) / den(1));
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

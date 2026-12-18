function problema_16_54()
  % Problema 16.54 (Alexander y Sadiku, 3.ª ed., sección 16.6): dos sistemas de primer orden en cascada.
  num = 3;                          % H(s) = H1 H2 = 3/[(s + 1)(s + 4)]
  den = conv([1 1], [1 4]);
  printf('H(s) = %s\n', '$\frac{3}{(s + 1)(s + 4)}$');
  printf('a) h(t) = %s 1/s\n', '$e^{-t} - e^{-4t}$');
  printf('a) h(0.5 s) = %.6g 1/s\n', inversa(num, den, 0.5));
  printf('a) h(1 s) = %.6g 1/s\n', inversa(num, den, 1));
  printf('b) estable = %s\n', 'sí: polos en −1 y −4, en el semiplano izquierdo');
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

function problema_16_4()
  % Problema 16.4 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): impulso de tensión y fuente controlada.
  num = 12.5;      % nodo o: 5 (5 - Vo)/2 = s Vo, así Vo(s) = 12.5/(s + 2.5)
  den = [1 2.5];
  printf('Vo(s) = %s V·s\n', '$\frac{12.5}{s + 2.5}$');
  printf('vo(t) = %s V\n', '$12.5e^{-2.5t}$');
  printf('vo(0.2 s) = %.6g V\n', inversa(num, den, 0.2));
  printf('vo(1 s) = %.6g V\n', inversa(num, den, 1));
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

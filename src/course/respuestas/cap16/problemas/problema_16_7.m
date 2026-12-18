function problema_16_7()
  % Problema 16.7 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuentes escalón de tensión y de corriente.
  num = [4 1];                     % Vo(s) = (4s + 1)/[s(s^2 + 1.5s + 1)], nodos a y o
  den = conv([1 0], [1 1.5 1]);
  printf('Vo(s) = %s V·s\n', '$\frac{4s + 1}{s(s^{2} + 1.5s + 1)}$');
  printf('vo(t) = %s V\n', '$1 - e^{-0.75t}(\cos(0.6614t) - 4.914\sin(0.6614t))$');
  printf('vo(0.5 s) = %.6g V\n', inversa(num, den, 0.5));
  printf('vo(2 s) = %.6g V\n', inversa(num, den, 2));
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

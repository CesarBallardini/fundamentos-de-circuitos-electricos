function problema_16_2()
  % Problema 16.2 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): tensión en el resistor de 2 Ω de una red RLC.
  num = 16 * [1 2];             % Vx(s) = 16(s + 2)/[s(3s^2 + 8s + 8)], del nodo x
  den = conv([3 8 8], [1 0]);
  printf('Vx(s) = %s V·s\n', '$\frac{5.333s + 10.67}{s(s^{2} + 2.667s + 2.667)}$');
  printf('vx(t) = %s V\n', '$4 - 4e^{-1.333t}\cos(0.9428t)$');
  printf('vx(0.5 s) = %.6g V\n', inversa(num, den, 0.5));
  printf('vx(2 s) = %.6g V\n', inversa(num, den, 2));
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

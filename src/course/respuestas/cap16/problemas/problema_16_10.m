function problema_16_10()
  % Problema 16.10 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): capacitor con un equivalente de Thevenin.
  num = 40;                               % Vo(s) = 40/[(s + 2)(s + 4) + 4] = 40/(s^2 + 6s + 12)
  den = conv([1 2], [1 4]) + [0 0 4];
  printf('Vth(s) = %s V·s\n', '$\frac{40}{(s + 2)(s + 4)}$');
  printf('Zth(s) = %s Ω\n', '$\frac{4}{s + 4}$');
  printf('Vo(s) = %s V·s\n', '$\frac{40}{s^{2} + 6s + 12}$');
  printf('vo(t) = %s V\n', '$23.09e^{-3t}\sin(1.732t)$');
  printf('vo(0.5 s) = %.6g V\n', inversa(num, den, 0.5));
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

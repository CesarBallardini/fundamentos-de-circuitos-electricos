function problema_16_3()
  % Problema 16.3 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): inductor con un escalón y un impulso.
  num = 10 * [2 4];             % I(s) = 10 Is/(s + 15) con Is = (2s + 4)/s, en mA
  den = conv([1 0], [1 15]);
  printf('I(s) = %s mA·s\n', '$\frac{20s + 40}{s(s + 15)}$');
  printf('i(t) = %s mA\n', '$2.667 + 17.33e^{-15t}$');
  printf('i(0.05 s) = %.6g mA\n', inversa(num, den, 0.05));
  printf('i(0.2 s) = %.6g mA\n', inversa(num, den, 0.2));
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

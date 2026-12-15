function problema_16_41()
  % Problema 16.41 (Alexander y Sadiku, 3.ª ed., sección 16.4): RL paralelo con corriente inicial.
  num = [-2 6];                     % IL(s) = (6 - 2s)/[(s + 1)(s + 4)]
  den = conv([1 1], [1 4]);
  printf('IL(s) = %s A·s\n', '$\frac{-2s + 6}{(s + 1)(s + 4)}$');
  printf('iL(t) = %s A\n', '$2.667e^{-t} - 4.667e^{-4t}$');
  printf('iL(0.5 s) = %.6g A\n', inversa(num, den, 0.5));
  printf('iL(1 s) = %.6g A\n', inversa(num, den, 1));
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

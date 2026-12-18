function problema_16_61()
  % Problema 16.61 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): admitancia con un polo y un cero.
  K = 0.25; E = 8;
  num = K * E * [1 1];              % I(s) = K E (s + 1)/[s(s + 3)]
  den = conv([1 0], [1 3]);
  printf('a) Y(s) = %s S\n', '$\frac{0.25s + 0.25}{s + 3}$');
  printf('b) i(t) = %s A\n', '$0.6667 + 1.333e^{-3t}$');
  printf('b) i(0.5 s) = %.6g A\n', inversa(num, den, 0.5));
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

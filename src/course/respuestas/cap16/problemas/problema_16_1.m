function problema_16_1()
  % Problema 16.1 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): corriente de un RLC serie ante un escalón.
  num = 1;          % I(s) = 1/(s^2 + s + 1): lazo (1 + 1/s + s) I = 1/s
  den = [1 1 1];
  printf('I(s) = %s A·s\n', '$\frac{1}{s^{2} + s + 1}$');
  printf('i(t) = %s A\n', '$1.155e^{-0.5t}\sin(0.866t)$');
  printf('i(1 s) = %.6g A\n', inversa(num, den, 1));
  printf('i(2 s) = %.6g A\n', inversa(num, den, 2));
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

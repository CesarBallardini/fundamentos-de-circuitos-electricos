function problema_16_29()
  % Problema 16.29 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): transformador ideal con carga RC.
  num = 10 * [2 1];                 % Io(s) = 10(2s + 1)/[(s + 1)(2s + 3)]
  den = conv([1 1], [2 3]);
  printf('Io(s) = %s A·s\n', '$\frac{10s + 5}{(s + 1)(s + 1.5)}$');
  printf('io(t) = %s A\n', '$-10e^{-t} + 20e^{-1.5t}$');
  printf('io(0.5 s) = %.6g A\n', inversa(num, den, 0.5));
  printf('io(1 s) = %.6g A\n', inversa(num, den, 1));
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

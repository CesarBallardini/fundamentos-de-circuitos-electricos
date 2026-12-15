function problema_16_42()
  % Problema 16.42 (Alexander y Sadiku, 3.ª ed., sección 16.4): respuesta al impulso con un polo doble.
  num = [1 4];                      % H(s) = (s + 4)/[(s + 1)(s + 2)^2]
  den = conv([1 1], [1 4 4]);
  printf('h(t) = %s\n', '$3e^{-t} - 3e^{-2t} - 2te^{-2t}$');
  printf('h(0.5 s) = %.6g\n', inversa(num, den, 0.5));
  printf('h(1 s) = %.6g\n', inversa(num, den, 1));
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

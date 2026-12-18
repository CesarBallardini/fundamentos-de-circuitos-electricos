function problema_16_25()
  % Problema 16.25 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): RLC serie con fuente coseno y C cargado.
  num = [2 12 50 192];                          % V(s) = (2s^3 + 12s^2 + 50s + 192)/[(s + 3)^2 (s^2 + 16)]
  den = conv(conv([1 3], [1 3]), [1 0 16]);
  printf('V(s) = %s V·s\n', '$\frac{2s^{3} + 12s^{2} + 50s + 192}{(s + 3)^{2}(s^{2} + 16)}$');
  printf('v(t) = %s V\n', '$2.202e^{-3t} + 3.84te^{-3t} - 0.2016\cos(4t) + 0.6912\sin(4t)$');
  printf('v(0.5 s) = %.6g V\n', inversa(num, den, 0.5));
  printf('v(2 s) = %.6g V\n', inversa(num, den, 2));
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

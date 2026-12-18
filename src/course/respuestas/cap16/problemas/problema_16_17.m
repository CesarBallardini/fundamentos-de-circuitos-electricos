function problema_16_17()
  % Problema 16.17 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): puente con una fuente de tensión flotante.
  num = [2 4 4];                              % Io(s) = (2s^2 + 4s + 4)/[s(s + 1)(s^2 + 1)]
  den = conv(conv([1 0], [1 1]), [1 0 1]);
  printf('Io(s) = %s A·s\n', '$\frac{2s^{2} + 4s + 4}{s(s + 1)(s^{2} + 1)}$');
  printf('io(t) = %s A\n', '$4 - e^{-t} - 3\cos(t) + \sin(t)$');
  printf('io(0.5 s) = %.6g A\n', inversa(num, den, 0.5));
  printf('io(2 s) = %.6g A\n', inversa(num, den, 2));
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

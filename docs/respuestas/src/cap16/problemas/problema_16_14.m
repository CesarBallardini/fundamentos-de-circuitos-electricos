function problema_16_14()
  % Problema 16.14 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuente que pasa de 5 V a 15 V en t = 0.
  num = [25 50 30];                % Io(s) = (25s^2 + 50s + 30)/[s(5s^2 + 6s + 2)], con io(0) = 5 A
  den = conv([1 0], [5 6 2]);
  printf('Io(s) = %s A·s\n', '$\frac{5s^{2} + 10s + 6}{s(s^{2} + 1.2s + 0.4)}$');
  printf('io(t) = %s A\n', '$15 - e^{-0.6t}(10\cos(0.2t) + 10\sin(0.2t))$');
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

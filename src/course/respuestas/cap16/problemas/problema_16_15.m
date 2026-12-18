function problema_16_15()
  % Problema 16.15 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuente controlada por la tensión de 10 Ω.
  num = -5 * [1 0 20];                  % Vx(s) = -5(s^2 + 20)/[(s + 2)(s^2 + 0.5s - 40)]
  den = conv([1 2], [1 0.5 -40]);
  printf('Vx(s) = %s V·s\n', '$\frac{-5s^{2} - 100}{(s + 2)(s - 6.079)(s + 6.579)}$');
  printf('vx(t) = %s V\n', '$-2.785e^{6.079t} + 3.243e^{-2t} - 5.459e^{-6.579t}$');
  printf('vx(0.2 s) = %.6g V\n', inversa(num, den, 0.2));
  printf('vx(0.5 s) = %.6g V\n', inversa(num, den, 0.5));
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

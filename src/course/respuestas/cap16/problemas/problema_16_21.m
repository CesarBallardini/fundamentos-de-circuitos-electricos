function problema_16_21()
  % Problema 16.21 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): filtro en pi ante un escalón de corriente.
  num = 20;                              % Vo(s) = 20/[s(s^3 + 0.5s^2 + 3s + 1)]
  den = conv([1 0], [1 0.5 3 1]);
  printf('Vo(s) = %s V·s\n', '$\frac{20}{s(s + 0.3395)(s^{2} + 0.1605s + 2.946)}$');
  printf('vo(t) = %s V\n', '$20 - 19.6e^{-0.3395t} - e^{-0.08025t}(0.4043\cos(1.714t) + 3.899\sin(1.714t))$');
  printf('vo(1 s) = %.6g V\n', inversa(num, den, 1));
  printf('vo(5 s) = %.6g V\n', inversa(num, den, 5));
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

function problema_16_26()
  % Problema 16.26 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): integrador con pérdidas ante una exponencial.
  R1 = 20e3; Rf = 10e3; C = 50e-6;
  num = -3 * Rf / R1;                   % Vo = -(Rf/R1)/(1 + s Rf C) 3/(s + 5) = -3/[(s + 2)(s + 5)]
  den = conv([Rf * C, 1], [1 5]);
  printf('Vo(s) = %s V·s\n', '$-\frac{3}{(s + 2)(s + 5)}$');
  printf('vo(t) = %s V\n', '$-e^{-2t} + e^{-5t}$');
  printf('vo(0.2 s) = %.6g V\n', inversa(num, den, 0.2));
  printf('vo(1 s) = %.6g V\n', inversa(num, den, 1));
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

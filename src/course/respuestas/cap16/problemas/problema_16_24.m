function problema_16_24()
  % Problema 16.24 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): capacitor cargado que pasa a un inductor.
  C = 0.01; L = 0.25; v0 = 12;
  num = [C * v0, 0];        % V(s) = C v0 s/(C s^2 + 1/L) = 12s/(s^2 + 400)
  den = [C, 0, 1 / L];
  printf('V(s) = %s V·s\n', '$\frac{12s}{s^{2} + 400}$');
  printf('v(t) = %s V\n', '$12\cos(20t)$');
  printf('v(0.05 s) = %.6g V\n', inversa(num, den, 0.05));
  printf('v(0.1 s) = %.6g V\n', inversa(num, den, 0.1));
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

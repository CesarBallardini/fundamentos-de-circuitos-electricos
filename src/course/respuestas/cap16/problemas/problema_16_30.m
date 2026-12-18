function problema_16_30()
  % Problema 16.30 (Alexander y Sadiku, 3.ª ed., sección 16.4): salida de un sistema impropio ante una exponencial.
  num = [4 0 0];                    % Y(s) = 4s^2/[(3s + 1)(s + 1/3)]; residue deja aparte la constante 4/3
  den = conv([3 1], [1 1/3]);
  printf('Y(s) = %s\n', '$\frac{1.333s^{2}}{(s + 0.3333)^{2}}$');
  printf('y(t) = %s\n', '$1.333\delta(t) - 0.8889e^{-0.3333t} + 0.1481te^{-0.3333t}$');
  printf('y(1 s) = %.6g\n', inversa(num, den, 1));
  printf('y(3 s) = %.6g\n', inversa(num, den, 3));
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

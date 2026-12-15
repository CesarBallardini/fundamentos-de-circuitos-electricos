function problema_16_16()
  % Problema 16.16 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): fuente que se apaga y otra que se enciende.
  num = [-1 0 6.5];                     % Io(s) = (6.5 - s^2)/[(s + 2)(s^2 + s + 1.5)]
  den = conv([1 2], [1 1 1.5]);
  printf('Io(s) = %s A·s\n', '$\frac{-s^{2} + 6.5}{(s + 2)(s^{2} + s + 1.5)}$');
  printf('io(t) = %s A\n', '$0.7143e^{-2t} - e^{-0.5t}(1.714\cos(1.118t) - 3.194\sin(1.118t))$');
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

function problema_16_32()
  % Problema 16.32 (Alexander y Sadiku, 3.ª ed., sección 16.4): sistema de segundo orden ante dos entradas.
  h_num = [1 3]; h_den = [1 4 5];                          % H(s) = (s + 3)/(s^2 + 4s + 5)
  num_a = h_num; den_a = conv(h_den, [1 0]);               % a) X = 1/s
  num_b = 6 * h_num; den_b = conv(h_den, [1 4 4]);         % b) X = 6/(s + 2)^2
  printf('a) Y(s) = %s\n', '$\frac{s + 3}{s(s^{2} + 4s + 5)}$');
  printf('a) y(t) = %s\n', '$0.6 - e^{-2t}(0.6\cos(t) + 0.2\sin(t))$');
  printf('a) y(1 s) = %.6g\n', inversa(num_a, den_a, 1));
  printf('b) Y(s) = %s\n', '$\frac{6s + 18}{(s + 2)^{2}(s^{2} + 4s + 5)}$');
  printf('b) y(t) = %s\n', '$6e^{-2t} + 6te^{-2t} - e^{-2t}(6\cos(t) + 6\sin(t))$');
  printf('b) y(1 s) = %.6g\n', inversa(num_b, den_b, 1));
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

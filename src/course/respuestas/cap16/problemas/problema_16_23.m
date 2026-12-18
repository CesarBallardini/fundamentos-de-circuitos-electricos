function problema_16_23()
  % Problema 16.23 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): RLC paralelo con dos condiciones iniciales.
  car = [1 8 20];                                % s^2 + 8s + 20: polos -4 +- j2
  num_v = [5 480]; den_v = car;                  % V(s)
  num_i = [-8 -59 320]; den_i = conv([4 0], car);   % I(s) = V/(4s) - 2/s
  printf('V(s) = %s V·s\n', '$\frac{5s + 480}{s^{2} + 8s + 20}$');
  printf('I(s) = %s A·s\n', '$\frac{-2s^{2} - 14.75s + 80}{s(s^{2} + 8s + 20)}$');
  printf('v(t) = %s V\n', '$e^{-4t}(5\cos(2t) + 230\sin(2t))$');
  printf('v(0.1 s) = %.6g V\n', inversa(num_v, den_v, 0.1));
  printf('i(t) = %s A\n', '$4 - e^{-4t}(6\cos(2t) + 11.37\sin(2t))$');
  printf('i(0.1 s) = %.6g A\n', inversa(num_i, den_i, 0.1));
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

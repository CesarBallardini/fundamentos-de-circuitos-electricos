function problema_16_22()
  % Problema 16.22 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): tensiones de nodo de una red RLC.
  den = conv([1 1], [8 14 9]);
  num1 = 12 * [8 12 6];          % V1(s) = 12(8s^2 + 12s + 6)/[(s + 1)(8s^2 + 14s + 9)]
  num2 = 72;                     % V2(s) = 72/[(s + 1)(8s^2 + 14s + 9)]
  printf('V1(s) = %s V·s\n', '$\frac{12s^{2} + 18s + 9}{(s + 1)(s^{2} + 1.75s + 1.125)}$');
  printf('V2(s) = %s V·s\n', '$\frac{9}{(s + 1)(s^{2} + 1.75s + 1.125)}$');
  printf('v1(t) = %s V\n', '$8e^{-t} + e^{-0.875t}(4\cos(0.5995t) - 5.838\sin(0.5995t))$');
  printf('v1(1 s) = %.6g V\n', inversa(num1, den, 1));
  printf('v2(t) = %s V\n', '$24e^{-t} - e^{-0.875t}(24\cos(0.5995t) - 5.004\sin(0.5995t))$');
  printf('v2(1 s) = %.6g V\n', inversa(num2, den, 1));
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

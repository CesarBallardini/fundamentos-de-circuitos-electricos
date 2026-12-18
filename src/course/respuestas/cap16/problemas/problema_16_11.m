function problema_16_11()
  % Problema 16.11 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): corrientes de malla de una red RL.
  den2 = [1 9 16];                          % 4 det de la matriz de mallas
  num1 = 10 * [5 16];                       % I1(s) = 10(5s + 16)/[s(s^2 + 9s + 16)]
  den1 = conv([1 0], den2);
  num2 = 10;                                % I2(s) = 10/(s^2 + 9s + 16)
  printf('I1(s) = %s A·s\n', '$\frac{50s + 160}{s(s + 2.438)(s + 6.562)}$');
  printf('I2(s) = %s A·s\n', '$\frac{10}{(s + 2.438)(s + 6.562)}$');
  printf('i1(t) = %s A\n', '$10 - 3.787e^{-2.438t} - 6.213e^{-6.562t}$');
  printf('i1(0.5 s) = %.6g A\n', inversa(num1, den1, 0.5));
  printf('i2(t) = %s A\n', '$2.425e^{-2.438t} - 2.425e^{-6.562t}$');
  printf('i2(0.5 s) = %.6g A\n', inversa(num2, den2, 0.5));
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

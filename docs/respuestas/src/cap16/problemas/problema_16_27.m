function problema_16_27()
  % Problema 16.27 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): escalera con dos bobinas acopladas.
  den = conv([1 3], [3 8 1]);       % (s + 3) det, det = (2s + 1)(2s + 2) - (s - 1)^2
  num1 = 10 * [2 2];                % I1(s) = 10(2s + 2)/[(s + 3) det]
  num2 = -10 * [1 -1];              % I2(s) = -10(s - 1)/[(s + 3) det]
  printf('I1(s) = %s A·s\n', '$\frac{6.667s + 6.667}{(s + 0.1315)(s + 2.535)(s + 3)}$');
  printf('I2(s) = %s A·s\n', '$\frac{-3.333s + 3.333}{(s + 0.1315)(s + 2.535)(s + 3)}$');
  printf('i1(t) = %s A\n', '$0.8397e^{-0.1315t} + 9.16e^{-2.535t} - 10e^{-3t}$');
  printf('i1(0.5 s) = %.6g A\n', inversa(num1, den, 0.5));
  printf('i2(t) = %s A\n', '$0.547e^{-0.1315t} - 10.55e^{-2.535t} + 10e^{-3t}$');
  printf('i2(0.5 s) = %.6g A\n', inversa(num2, den, 0.5));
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

function problema_16_12()
  % Problema 16.12 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): nodo RC con fuente de corriente e inductor.
  num = [3 13];                        % Vo(s) = (3s + 13)/[(s + 1)(2s^2 + 0.25s + 1)]
  den = conv([1 1], [2 0.25 1]);
  printf('Vo(s) = %s V·s\n', '$\frac{1.5s + 6.5}{(s + 1)(s^{2} + 0.125s + 0.5)}$');
  printf('vo(t) = %s V\n', '$3.636e^{-t} - e^{-0.0625t}(3.636\cos(0.7043t) - 6.97\sin(0.7043t))$');
  printf('vo(1 s) = %.6g V\n', inversa(num, den, 1));
  printf('vo(3 s) = %.6g V\n', inversa(num, den, 3));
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

function ejemplo_16_7()
  % Ejemplo 16.7 (Alexander y Sadiku, 3.ª ed., sección 16.4, p. 727): respuesta al impulso de una H(s) impropia.
  % H = Y/X = 10(s + 1)^2/[(s + 1)^2 + 16]; residue da la parte entera k = 10 (el impulso) y el par -1 +- j4.
  % Respuesta del libro: h(t) = 10 delta(t) - 40 e^(-t) sen(4t) u(t).
  num = 10 * conv([1 1], [1 1]);       % H(s) = 10(s + 1)^2/[(s + 1)^2 + 16]
  den = conv([1 1], [1 1]) + [0 0 16];
  [~, ~, k] = residue(num, den);       % k: la parte entera de H, el coeficiente del impulso
  printf('coeficiente de δ(t) = %.6g\n', k);
  printf('h(0.5 s) = %.6g 1/s\n', inversa(num, den, 0.5));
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

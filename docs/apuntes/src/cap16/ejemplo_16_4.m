function ejemplo_16_4()
  % Ejemplo 16.4 (Alexander y Sadiku, 3.ª ed., sección 16.3, p. 722): un circuito con dos condiciones iniciales.
  % Nodo V1: (C s^2 + s/R + 1/L) V1 = Vs/R - i(0) + C v(0) s, V1(s) = (5s + 40)/[(s + 1)(s + 2)].
  % Respuesta del libro: v1(t) = (35e^(-t) - 30e^(-2t)) u(t) V.
  R = 10 / 3; L = 5; C = 0.1; Vs = 10; i0 = -1; v0 = 5;
  num = [C * v0, Vs / R - i0];        % (C s^2 + s/R + 1/L) V1 = C v0 s + Vs/R - i0
  den = [C, 1 / R, 1 / L];
  p = sort(real(roots(den)), 'descend');   % -1 y -2
  printf('K1 (polo −1) = %.6g V\n', residuo(num, den, p(1)));
  printf('K2 (polo −2) = %.6g V\n', residuo(num, den, p(2)));
  printf('v1(1 s) = %.6g V\n', inversa(num, den, 1));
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

function k = residuo(num, den, p)
  % Residuo de N(s)/D(s) en un polo simple p: N(p)/D'(p).
  k = polyval(num, p) / polyval(polyder(den), p);
end

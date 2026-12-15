function ejemplo_16_3()
  % Ejemplo 16.3 (Alexander y Sadiku, 3.ª ed., sección 16.2, p. 721): un inductor con corriente inicial.
  % (R + sL) I = Vo/s + L Io, I(s) = (L Io s + Vo)/[s(Ls + R)]. Datos supuestos: R = 2, L = 1, Io = 1, Vo = 10.
  % Respuesta del libro: i(t) = (Io - Vo/R) e^(-t/tau) + Vo/R, con tau = L/R.
  R = 2; L = 1; Io = 1; Vo = 10;      % datos supuestos
  num = [L * Io, Vo];                 % I(s) = (L Io s + Vo)/[s(Ls + R)]
  den = conv([1 0], [L R]);
  tau = -1 / roots([L R]);            % el polo es -R/L
  printf('tau = %.6g s\n', tau);
  printf('i final = %.6g A\n', residuo(num, den, 0));
  printf('i(0.5 s) = %.6g A\n', inversa(num, den, 0.5));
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

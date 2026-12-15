function ejemplo_16_6()
  % Ejemplo 16.6 (Alexander y Sadiku, 3.ª ed., sección 16.3, p. 724): equivalente de Thevenin con fuente dependiente.
  % Thevenin: Vth = 50/s, Zth = 2s + 3; Vo = 5 Vth/(5 + Zth) = 125/[s(s + 4)].
  % Respuesta del libro: vo(t) = 31.25 (1 - e^(-4t)) u(t) V.
  vth = 5 * 10;                       % Vth = 50/s
  zth = [2 3];                        % Zth = Vth/Isc = 2s + 3
  carga = 5;
  num = carga * vth;                  % Vo = 5 Vth/(5 + Zth)
  den = conv([1 0], zth + [0 carga]);
  polo = roots(zth + [0 carga]);
  printf('polo = %.6g 1/s\n', polo);
  printf('vo final = %.6g V\n', residuo(num, den, 0));
  printf('vo(0.5 s) = %.6g V\n', inversa(num, den, 0.5));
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

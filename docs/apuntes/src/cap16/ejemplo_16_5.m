function ejemplo_16_5()
  % Ejemplo 16.5 (Alexander y Sadiku, 3.ª ed., sección 16.3, p. 723): el ejemplo 16.4 por superposición.
  % Superposición en el nodo del ejemplo 16.4: una fuente por vez, con el denominador C s^2 + s/R + 1/L.
  % Respuesta del libro: v1 = 30e^(-t) - 30e^(-2t), v2 = 10e^(-t) - 10e^(-2t), v3 = -5e^(-t) + 10e^(-2t) V.
  R = 10 / 3; L = 5; C = 0.1; Vs = 10; i0 = -1; v0 = 5;
  den = [C, 1 / R, 1 / L];
  v1 = inversa(Vs / R, den, 1);        % sólo la fuente de entrada
  v2 = inversa(-i0, den, 1);           % sólo la corriente inicial del inductor
  v3 = inversa([C * v0, 0], den, 1);   % sólo la tensión inicial del capacitor
  printf('v1(1 s) = %.6g V\n', v1);
  printf('v2(1 s) = %.6g V\n', v2);
  printf('v3(1 s) = %.6g V\n', v3);
  printf('suma (1 s) = %.6g V\n', v1 + v2 + v3);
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

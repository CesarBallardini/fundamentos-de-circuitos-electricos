function problema_11_35()
  % Problema 11.35 (Alexander y Sadiku, 3.ª ed., sección 11.4): valor eficaz de una escalera.
  % Valor eficaz: raíz del promedio de x² en un período, integrado tramo por tramo.
  Vrms = rms_tramos({0, 1, 10; 1, 2, 20; 2, 3, 30; 3, 4, 30; 4, 5, 20; 5, 6, 10}, 6);
  printf('Vrms = %.6g V\n', Vrms);
end

function x = rms_tramos(tramos, periodo)
  % Valor eficaz de una onda polinómica por tramos que cubren un período.
  % tramos: una fila {t0, t1, [c0 c1 ...]} por tramo, con x(t) = c0 + c1 t + ... en t0 < t < t1.
  total = 0;
  for k = 1:size(tramos, 1)
    p = fliplr(tramos{k, 3});        % polyval usa el orden descendente
    primitiva = polyint(conv(p, p)); % primitiva de x^2
    total = total + polyval(primitiva, tramos{k, 2}) - polyval(primitiva, tramos{k, 1});
  end
  x = sqrt(total / periodo);
end

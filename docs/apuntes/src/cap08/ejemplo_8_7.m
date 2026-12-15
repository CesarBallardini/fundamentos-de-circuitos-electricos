function ejemplo_8_7()
  % Ejemplo 8.7 (Alexander y Sadiku, 3.ª ed., sección 8.5, pp. 333–336): respuesta escalón de un RLC serie.
  % 24 V, R y 1 H; 0.25 F con 1 ohm en paralelo que se desconecta en t = 0; R = 5, 4 y 1 ohm.
  % Respuesta del libro: 24 + (4/3)(-16e^(-t) + e^(-4t)); 24 - 19.2(1 + t)e^(-2t);
  % 24 + (21.69 sen 1.936t - 12 cos 1.936t)e^(-0.5t) V.
  Vs = 24;  L = 1;  C = 0.25;
  omega0 = 1 / sqrt(L * C);
  casos = {5, 'A', 'V'; 4, 'A', 'V/s'; 1, 'B', 'V'};
  r = cell(0, 2);
  for k = 1:3
    R = casos{k, 1};
    i0 = Vs / (R + 1);
    v0 = 1 * i0;
    [c1, c2] = coeficientes(R / (2 * L), omega0, v0 - Vs, i0 / C);   % parte transitoria v - 24
    r(end + 1, :) = {sprintf('i(0) (R = %g Ω) [A]', R), i0};
    r(end + 1, :) = {sprintf('v(0) (R = %g Ω) [V]', R), v0};
    r(end + 1, :) = {sprintf('%s1 (R = %g Ω) [V]', casos{k, 2}, R), c1};
    r(end + 1, :) = {sprintf('%s2 (R = %g Ω) [%s]', casos{k, 2}, R, casos{k, 3}), c2};
  end
  r(end + 1, :) = {'v(∞) [V]', Vs};
  imprimir(r);
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end

function [c1, c2] = coeficientes(alfa, omega0, x0, dx0)
  % Coeficientes de x(t) - x(inf), con x0 y dx0 su valor y su derivada en 0+.
  % Sobreamortiguado: A1 e^(s1 t) + A2 e^(s2 t), con s1 la raíz lenta; crítico: (A1 + A2 t) e^(-alfa t);
  % subamortiguado: (B1 cos(wd t) + B2 sin(wd t)) e^(-alfa t).
  if abs(alfa - omega0) <= 1e-9 * omega0
    c1 = x0;
    c2 = dx0 + alfa * x0;
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    s1 = -alfa + raiz;
    s2 = -alfa - raiz;
    c1 = (dx0 - s2 * x0) / (s1 - s2);
    c2 = x0 - c1;
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    c1 = x0;
    c2 = (dx0 + alfa * x0) / omega_d;
  end
end

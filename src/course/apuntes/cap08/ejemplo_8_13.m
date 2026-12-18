function ejemplo_8_13()
  % Ejemplo 8.13 (Alexander y Sadiku, 3.ª ed., sección 8.9, pp. 348–349): un inductor cargado pasa a un RC paralelo.
  % 4 A con 5 ohm cargan 7 H; el interruptor lo pasa a 1/42 F descargado y 6 ohm.
  % Respuesta del libro: i(t) = 4.8e^(-t) - 0.8e^(-6t) A.
  R = 6;  L = 7;  C = 1 / 42;
  i0 = 4;  v0 = 0;
  alfa = 1 / (2 * R * C);
  omega0 = 1 / sqrt(L * C);
  raiz = sqrt(alfa^2 - omega0^2);
  s1 = -alfa + raiz;  s2 = -alfa - raiz;
  [a1, a2] = coeficientes(alfa, omega0, i0, v0 / L);
  imprimir({'i(0) [A]', i0; 'v(0) [V]', v0; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 's1 [1/s]', s1; ...
            's2 [1/s]', s2; 'A1 [A]', a1; 'A2 [A]', a2; 'i(1 s) [A]', a1 * exp(s1) + a2 * exp(s2)});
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

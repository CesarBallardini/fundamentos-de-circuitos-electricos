function problema_de_practica_8_7()
  % Problema de práctica 8.7 (Alexander y Sadiku, 3.ª ed., sección 8.5, p. 336): respuesta escalón de un RLC en serie.
  % 12 V, 1 ohm y 2 ohm en a; 1/40 F (v) que pasa a b, con 2.5 H, 10 ohm (vR) y 10 V.
  % Respuesta del libro: v = 10 - (1.1547 sen 3.464t + 2 cos 3.464t)e^(-2t) V, vR = 2.31e^(-2t) sen 3.464t V.
  V12 = 12;  R1 = 1;  R2 = 2;  V10 = 10;  L = 2.5;  R = 10;  C = 1 / 40;
  v0 = V12 * R2 / (R1 + R2);
  i0 = 0;
  v_inf = V10;
  dv0 = i0 / C;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * C);
  omega_d = sqrt(omega0^2 - alfa^2);
  [a, b] = coeficientes(alfa, omega0, v0 - v_inf, dv0);
  k_vr = -R * C * (alfa * b + omega_d * a);
  t = 0.5;
  imprimir({'v(0) [V]', v0; 'i(0) [A]', i0; 'v(∞) [V]', v_inf; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; ...
            'ωd [rad/s]', omega_d; 'A [V]', a; 'B [V]', b; 'coeficiente de vR [V]', k_vr; ...
            'v(0.5 s) [V]', v_inf + valor(alfa, omega0, a, b, t); ...
            'vR(0.5 s) [V]', k_vr * exp(-alfa * t) * sin(omega_d * t)});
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

function x = valor(alfa, omega0, c1, c2, t)
  % x(t) - x(inf) con los coeficientes de coeficientes(), en el instante t.
  if abs(alfa - omega0) <= 1e-9 * omega0
    x = (c1 + c2 * t) .* exp(-alfa * t);
  elseif alfa > omega0
    raiz = sqrt(alfa^2 - omega0^2);
    x = c1 * exp((-alfa + raiz) * t) + c2 * exp((-alfa - raiz) * t);
  else
    omega_d = sqrt(omega0^2 - alfa^2);
    x = exp(-alfa * t) .* (c1 * cos(omega_d * t) + c2 * sin(omega_d * t));
  end
end

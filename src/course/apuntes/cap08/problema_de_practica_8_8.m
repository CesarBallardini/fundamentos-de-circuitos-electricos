function problema_de_practica_8_8()
  % Problema de práctica 8.8 (Alexander y Sadiku, 3.ª ed., sección 8.6, p. 339): un LC en paralelo sin pérdidas.
  % 20u(t) A, 0.2 F (v) y 5 H (i hacia abajo) en paralelo.
  % Respuesta del libro: i(t) = 20(1 - cos t) A, v(t) = 100 sen t V.
  Is = 20;  C = 0.2;  L = 5;
  omega0 = 1 / sqrt(L * C);
  amplitud_v = L * Is * omega0;
  imprimir({'ω0 [rad/s]', omega0; 'i(∞) [A]', Is; 'amplitud de v [V]', amplitud_v; ...
            'i(1 s) [A]', Is * (1 - cos(omega0)); 'v(1 s) [V]', amplitud_v * sin(omega0); 'i máxima [A]', 2 * Is});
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

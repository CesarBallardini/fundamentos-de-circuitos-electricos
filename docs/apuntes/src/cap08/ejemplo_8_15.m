function ejemplo_8_15()
  % Ejemplo 8.15 (Alexander y Sadiku, 3.ª ed., sección 8.10, pp. 351–352): dual de un circuito de tres mallas.
  % Dual de la figura 8.48: 10 V, 2 F, 5 H, 20 ohm y 3 A.
  % Respuesta del libro: 10 A, 2 H, 5 F, 1/20 ohm y 3 V.
  V = 10;  C = 2;  L = 5;  R = 20;  i_s = 3;   % elementos del original
  imprimir({'fuente de corriente [A]', V; 'inductor [H]', C; 'capacitor [F]', L; 'resistor [Ω]', 1 / R; ...
            'fuente de tensión [V]', i_s});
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

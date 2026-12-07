function varargout = ejemplo_3_11()
  % Ejemplo 3.11 (Alexander y Sadiku, 3.a ed., seccion 3.8): fuente de tension controlada por tension
  % (figuras 3.34 y 3.35). Planteo MNA: incognitas [vs; va; vx; vb; iV; iE].
  % E1 = 3 vo entre x (-) y b (+), con vo = vb.
  % Respuesta del libro: i1 = i2 = 1.333 A, i3 = 2.67 A.
  A = [ 1/4, -1/4,                0,    0,             1,  0;    % nodo s
       -1/4,  1/4 + 1/2 + 1 + 1/2, -1/2, -1,            0,  0;    % nodo a
        0,   -1/2,                1/2,  0,             0, -1;    % nodo x
        0,   -1,                  0,    1 + 1/8 + 1/4, 0,  1;    % nodo b
        1,    0,                  0,    0,             0,  0;    % vs = 24
        0,    0,                 -1,    1 - 3,         0,  0];   % vb - vx = 3 vb
  b = [0; 0; 0; 0; 24; 0];
  x = A \ b;
  vs = x(1); va = x(2); vx = x(3); vb = x(4); iV = x(5); iE = x(6);
  P = [(vs - va)^2/4, va^2/2, (va - vb)^2, (va - vx)^2/2, vb^2/8, vb^2/4, vs*iV, (vb - vx)*iE];
  r = struct('A', A, 'b', b, 'i1', va/2, 'i2', vb/8, 'i3', vb/4, 'vo', vb, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('i1 = %.4f A\ni2 = %.4f A\ni3 = %.4f A\n', r.i1, r.i2, r.i3);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_3_11();
%! assert(r.i1, 4/3, 1e-12);
%! assert(r.i2, 4/3, 1e-12);
%! assert(r.i3, 8/3, 1e-12);
%! assert(r.sumaP, 0, 1e-9);
